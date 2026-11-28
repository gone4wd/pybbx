import os
import tempfile
import unittest
from bbx_interpreter import BBxRuntimeError, run_source

SETUP = ('MKEYED "k.dat",5,0,50\nOPEN (1)"k.dat"\n'
         'FOR I=1 TO 7\nWRITE (1,KEY=STR(I))"R"+STR(I)\nNEXT I\nCLOSE (1)\nOPEN (1)"k.dat"\n')


def run(body):
    with tempfile.TemporaryDirectory() as d:
        return run_source(SETUP + body, base_dir=d)


class KeyFunctions(unittest.TestCase):
    def test_first_last_and_fresh_pointer(self):
        out = run('PRINT KEYF(1)+" "+KEYL(1)+" "+KEY(1)+" "+KEYN(1)\n')
        self.assertEqual(out.split(), ["1", "7", "1", "2"])

    def test_after_read(self):
        out = run('READ (1,KEY="3")A$\nPRINT KEYP(1)+" "+KEY(1)+" "+KEYN(1)\n')
        self.assertEqual(out.split(), ["3", "4", "5"])

    def test_end_of_file_errors(self):
        out = run('READ (1,KEY="7")A$\nX$=KEY(1,END=100)\nEND\n100 PRINT "eof ",ERR\n')
        self.assertIn("eof 2", out)
        out = run('X$=KEYP(1,ERR=100)\nEND\n100 PRINT "bof ",ERR\n')
        self.assertIn("bof 2", out)

    def test_end_overrides_err(self):
        out = run('READ (1,KEY="7")A$\nX$=KEY(1,ERR=100,END=200)\nEND\n100 PRINT "err"\nEND\n200 PRINT "end"\n')
        self.assertIn("end", out.split())

    def test_not_keyed_is_error_17(self):
        with self.assertRaises(BBxRuntimeError) as cm:
            run('SERIAL "s.txt"\nOPEN (2)"s.txt"\nX$=KEY(2)\n')
        self.assertIn("17", str(cm.exception))


if __name__ == "__main__":
    unittest.main()
