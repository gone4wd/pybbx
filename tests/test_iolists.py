import os
import tempfile
import unittest
from io import StringIO
from bbx_interpreter import BBxRuntimeError, run_source


def run(src, stdin=""):
    with tempfile.TemporaryDirectory() as d:
        return run_source(src, stdin_text=stdin, base_dir=d)


SETUP = 'MKEYED "k.dat",5,0,50\nOPEN (1)"k.dat"\n'


class ArrayAll(unittest.TestCase):
    def test_print_all_row_major(self):
        self.assertEqual(run('DIM X[2]\nX[0]=1;X[1]=2;X[2]=3\nPRINT X[ALL]\n'), "123\n")
        self.assertEqual(run('DIM M[1,1]\nM[0,0]=1;M[0,1]=2;M[1,0]=3;M[1,1]=4\nPRINT M[ALL]\n'), "1234\n")

    def test_write_read_all_through_a_record(self):
        src = (SETUP + 'DIM A$[2]\nA$[0]="a";A$[1]="b";A$[2]="c"\nWRITE (1,KEY="K")A$[ALL]\n'
               'DIM B$[2]\nREAD (1,KEY="K")B$[ALL]\nPRINT B$[0]+B$[1]+B$[2]\n')
        self.assertEqual(run(src), "abc\n")

    def test_input_all_from_console(self):
        self.assertEqual(run('DIM N[2]\nINPUT N[ALL]\nPRINT N[0]+N[1]*10+N[2]*100\n', "1\n2\n3\n"), "321\n")


class NullField(unittest.TestCase):
    def test_star_skips_a_field_on_read(self):
        src = SETUP + 'WRITE (1,KEY="K")"one","two","three"\nREAD (1,KEY="K")*,B$,C$\nPRINT B$+C$\n'
        self.assertEqual(run(src), "twothree\n")

    def test_star_is_an_empty_field_on_write(self):
        src = SETUP + 'WRITE (1,KEY="K")"a",*,"c"\nREAD (1,KEY="K")X$,Y$,Z$\nPRINT X$+"|"+Y$+"|"+Z$\n'
        self.assertEqual(run(src), "a||c\n")


class IoList(unittest.TestCase):
    def test_iolist_for_output_and_input(self):
        src = (SETUP + 'IOLIST A$,B$,N\nA$="x";B$="y";N=7\nWRITE (1,KEY="K")IOL=100\n'
               'A$="";B$="";N=0\nREAD (1,KEY="K")IOL=100\nPRINT A$+B$+STR(N)\nEND\n100 IOLIST A$,B$,N\n')
        self.assertEqual(run(src.replace("IOLIST A$,B$,N\nA$", "A$", 1).replace("IOL=100", "IOL=100")), "xy7\n")

    def test_iolist_is_skipped_when_executed(self):
        self.assertEqual(run('10 IOLIST A$\n20 PRINT "ok"\n'), "ok\n")

    def test_iolist_nesting_and_output_items_ignored_on_input(self):
        src = (SETUP + 'A$="p";B$="q"\nWRITE (1,KEY="K")IOL=200\nA$="";B$=""\nREAD (1,KEY="K")IOL=200\n'
               'PRINT A$+B$\nEND\n100 IOLIST A$\n150 IOLIST @(1,1),B$\n200 IOLIST IOL=100,IOL=150\n')
        self.assertEqual(run(src), "pq\n")

    def test_missing_iolist_is_an_error(self):
        with self.assertRaises(BBxRuntimeError):
            run('PRINT IOL=100\n100 PRINT "x"\n')


class VerifyOptions(unittest.TestCase):
    def test_string_match_branches(self):
        src = 'INPUT N$:("FRED"=2100,"MARY"=3000)\nPRINT "plain"\nEND\n2100 PRINT "fred"\nEND\n3000 PRINT "mary"\n'
        self.assertEqual(run(src, "MARY\n"), "mary\n")
        self.assertEqual(run(src, "FRED\n"), "fred\n")
        self.assertEqual(run(src, "BOB\n"), "plain\n")

    def test_len_range(self):
        self.assertEqual(run('INPUT A$:(LEN=2,4)\nPRINT A$\n', "abc\n"), "abc\n")
        with self.assertRaises(BBxRuntimeError):
            run('INPUT A$:(LEN=2,4)\nPRINT A$\n', "abcdefg\n")

    def test_numeric_range_and_decimals(self):
        self.assertEqual(run('INPUT N:(10)\nPRINT N\n', "7\n"), "7\n")
        for bad in ("11", "-1", "1.5"):
            with self.assertRaises(BBxRuntimeError):
                run('INPUT N:(10)\nPRINT N\n', bad + "\n")
        self.assertEqual(run('INPUT N:(-5.00)\nPRINT N\n', "-3.25\n"), "-3.25\n")


class Channel0(unittest.TestCase):
    def test_channel_zero_is_the_console(self):
        self.assertEqual(run('PRINT (0)"hi"\nINPUT (0)"name? ",N$\nPRINT N$\n', "bob\n"), "hi\nname? bob\n")

    def test_prompt_items_before_each_variable(self):
        self.assertEqual(run('INPUT "A: ",A$,"B: ",B$\nPRINT A$+B$\n', "1\n2\n"), "A: B: 12\n")


class IntegerVariables(unittest.TestCase):
    def test_integer_assignment_rules(self):
        self.assertEqual(run('A%=5\nB=3\nC%=B\nPRINT A%+C%+1\n'), "9\n")
        for bad in ("A%=1.5", "A%=3000000000", "DIM A%[2]\nA%[0]=0.5"):
            with self.assertRaises(BBxRuntimeError, msg=bad) as cm:
                run(bad + "\n")
            self.assertIn("41", str(cm.exception))

    def test_integer_names_do_not_clash_with_numerics(self):
        self.assertEqual(run('A=1\nA%=2\nPRINT A+A%\n'), "3\n")


if __name__ == "__main__":
    unittest.main()
