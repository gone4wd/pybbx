import os
import tempfile
import unittest
from bbx_interpreter import BBxRuntimeError, run_source


def run_with(files, main, stdin=""):
    with tempfile.TemporaryDirectory() as d:
        for name, text in files.items():
            with open(os.path.join(d, name), "w") as fh:
                fh.write(text)
        return run_source(main, stdin_text=stdin, base_dir=d)


class CallVerbs(unittest.TestCase):
    def test_by_reference_and_by_value(self):
        sub = 'ENTER W,X$,Y,Z$\nW=W+1\nX$="changed"\nY=99\nZ$="local"\nEXIT\n'
        main = 'A=1\nB$="orig"\nC=5\nD$="d"\nCALL "sub.bbx",A,B$,(C),D$+"x"\nPRINT A,B$,C,D$\n'
        self.assertEqual(run_with({"sub.bbx": sub}, main), "2changed5d\n")

    def test_callee_variables_are_separate(self):
        sub = 'ENTER\nEXIT\n'  # no list: shares all variables
        self.assertEqual(run_with({"s.bbx": sub.replace("EXIT", "V=V+1\nEXIT")}, 'V=1\nCALL "s.bbx"\nPRINT V\n'), "2\n")
        sub2 = 'V=100\nEND\n'
        self.assertEqual(run_with({"s.bbx": sub2}, 'V=1\nCALL "s.bbx"\nPRINT V\n'), "1\n")

    def test_label_entry_and_missing_label(self):
        sub = 'PRINT "top"\nEXIT\nHELLO: ENTER N\nPRINT "hello",N\nEXIT\n'
        self.assertEqual(run_with({"s.bbx": sub}, 'CALL "s.bbx::HELLO",7\n'), "hello7\n")
        out = run_with({"s.bbx": sub}, 'CALL "s.bbx::HELLO",7\nCALL "s.bbx::NOPE",ERR=OOPS\nOOPS: PRINT ERR\n')
        self.assertTrue(out.endswith("21\n"))

    def test_exit_number_is_error_in_caller(self):
        sub = 'EXIT 231\n'
        main = 'CALL "s.bbx",ERR=H\nPRINT "no"\nH: PRINT "err",ERR\n'
        self.assertEqual(run_with({"s.bbx": sub}, main), "err231\n")
        main = 'CALL "s.bbx",ERR=H\nH: PRINT ERR\n'
        self.assertEqual(run_with({"s.bbx": 'EXIT 127\n'}, main), "127\n")

    def test_untrapped_error_in_callee_goes_to_caller_err(self):
        main = 'CALL "s.bbx",ERR=H\nPRINT "no"\nEND\nH: PRINT ERR\n'
        self.assertEqual(run_with({"s.bbx": 'X=1/0\n'}, main), "40\n")

    def test_missing_program_is_error_12(self):
        self.assertEqual(run_with({}, 'CALL "none.bbx",ERR=H\nEND\nH: PRINT ERR\n'), "12\n")

    def test_array_all_is_shared(self):
        sub = 'ENTER X[ALL]\nX[1]=42\nEXIT\n'
        self.assertEqual(run_with({"s.bbx": sub}, 'DIM A[3]\nCALL "s.bbx",A[ALL]\nPRINT A[1]\n'), "42\n")

    def test_type_and_count_mismatch(self):
        sub = 'ENTER N\nEXIT\n'
        out = run_with({"s.bbx": sub}, 'CALL "s.bbx","text",ERR=H\nEND\nH: PRINT ERR\n')
        self.assertEqual(out, "26\n")
        out = run_with({"s.bbx": sub}, 'CALL "s.bbx",1,2,ERR=H\nEND\nH: PRINT ERR\n')
        self.assertEqual(out, "45\n")

    def test_integer_variable_matching(self):
        sub = 'ENTER N%\nEXIT\n'
        self.assertEqual(run_with({"s.bbx": sub}, 'CALL "s.bbx",3\nPRINT "ok"\n'), "ok\n")
        out = run_with({"s.bbx": sub}, 'A=3\nCALL "s.bbx",A,ERR=H\nEND\nH: PRINT ERR\n')
        self.assertEqual(out, "26\n")

    def test_second_enter_is_error(self):
        sub = 'ENTER A\nENTER B,ERR=H\nEXIT\nH: EXIT ERR\n'
        out = run_with({"s.bbx": sub}, 'CALL "s.bbx",1,ERR=X\nX: PRINT ERR\n')
        self.assertEqual(out, "49\n")

    def test_state_restored_after_call(self):
        sub = 'PRECISION 0\nSETERR NOWHERE\nEND\n'
        main = 'PRECISION 3\nCALL "s.bbx"\nPRINT 1/3\nGOSUB S\nEND\nS: PRINT "sub"\nRETURN\n'
        self.assertEqual(run_with({"s.bbx": sub.replace("SETERR NOWHERE\n", "")}, main), "0.333\nsub\n")

    def test_channels_stay_open_across_call(self):
        sub = 'OPEN (3) "f.txt"\nEXIT\n'
        main = 'SERIAL "f.txt"\nCALL "s.bbx"\nPRINT (3) "hi"\nCLOSE (3)\nPRINT "done"\n'
        self.assertEqual(run_with({"s.bbx": sub}, main), "done\n")

    def test_nested_calls(self):
        a = 'ENTER N\nCALL "b.bbx",N\nN=N*2\nEXIT\n'
        b = 'ENTER N\nN=N+1\nEXIT\n'
        self.assertEqual(run_with({"a.bbx": a, "b.bbx": b}, 'X=4\nCALL "a.bbx",X\nPRINT X\n'), "10\n")

    def test_release_stops_everything(self):
        self.assertEqual(run_with({"s.bbx": 'RELEASE\n'}, 'CALL "s.bbx"\nPRINT "never"\n'), "")

    def test_run_replaces_program(self):
        new = 'PRINT "second",V\nEND\n'
        self.assertEqual(run_with({"n.bbx": new}, 'V=5\nPRINT "first"\nRUN "n.bbx"\nPRINT "never"\n'),
                         "first\nsecond0\n")

    def test_run_keeps_channels(self):
        new = 'PRINT (4) "x"\nCLOSE (4)\nPRINT "ok"\n'
        main = 'SERIAL "f.txt"\nOPEN (4) "f.txt"\nRUN "n.bbx"\n'
        self.assertEqual(run_with({"n.bbx": new}, main), "ok\n")

    def test_run_missing_file_err(self):
        self.assertEqual(run_with({}, 'RUN "x.bbx",ERR=H\nH: PRINT ERR\n'), "12\n")

    def test_reset_clears_gosubs_loops_traps_and_precision(self):
        src = ('PRECISION 3\nSETERR H\nRESET\nPRINT 1/3\nGOSUB S\nEND\n'
               'S: RESET\nRETURN\nH: PRINT "trapped"\n')
        with self.assertRaises(BBxRuntimeError) as cm:  # RETURN after RESET has no GOSUB
            run_source(src)
        self.assertIn("49", str(cm.exception))

    def test_wait_uses_sleep(self):
        import io
        from bbxpy.interpreter import Interpreter
        it = Interpreter(stdin=io.StringIO(""), stdout=io.StringIO())
        slept = []
        it.sleep = slept.append
        it.load('WAIT 2\nWAIT 0\n')
        it.run()
        self.assertEqual(slept, [2, 0])


if __name__ == "__main__":
    unittest.main()
