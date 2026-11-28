import unittest
from bbx_interpreter import BBxRuntimeError, run_source


def run(src):
    return run_source(src)


class ErrorHandling(unittest.TestCase):
    def test_substring_rules(self):
        self.assertEqual(run('A$="HELLO"\nPRINT A$(0,0),"|",A$(6,0),"|",A$(2,3)\n').strip(), "||ELL")
        for bad in ('A$(0,1)', 'A$(7,0)', 'A$(4,3)', 'A$(2,-1)', 'A$(7)'):
            with self.assertRaises(BBxRuntimeError, msg=bad) as cm:
                run(f'A$="HELLO"\nB$={bad}\n')
            self.assertIn("47", str(cm.exception))

    def test_function_err(self):
        out = run('SETERR 900\nA=NUM("X",ERR=100)\nPRINT "no"\nEND\n100 PRINT "caught ",ERR\nEND\n900 PRINT "seterr"\nEND\n')
        self.assertIn("caught 26", out)

    def test_seterr_saved_and_reset_for_retry(self):
        src = ('SETERR 100\nX=1/0\nPRINT "done ",X\nEND\n'
               '100 PRINT "trap"\nIF Y=0 THEN Y=1; X=1; RETRY\nEND\n')
        self.assertIn("trap", run(src))


class InlineIfGosub(unittest.TestCase):
    def test_gosub_inside_inline_if_resumes_the_line(self):
        out = run('X=1\nIF X=1 THEN GOSUB SUB; PRINT "after"; GOTO DONE\nPRINT "skipped"\nDONE:\nEND\nSUB:\nPRINT "in sub"\nRETURN\n')
        self.assertEqual(out.split(), ["in", "sub", "after"])

    def test_else_branch_gosub(self):
        out = run('X=2\nIF X=1 THEN PRINT "no" ELSE GOSUB SUB; PRINT "after"\nEND\nSUB:\nPRINT "in sub"\nRETURN\n')
        self.assertEqual(out.split(), ["in", "sub", "after"])


if __name__ == "__main__":
    unittest.main()
