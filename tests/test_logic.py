import unittest
from bbx_interpreter import BBxRuntimeError, run_source


class LogicOperators(unittest.TestCase):
    def test_and_or_are_logical(self):
        self.assertEqual(run_source("PRINT 6 AND 3\nPRINT 2 AND 4\nPRINT 5 OR 0\nPRINT 0 OR 0\n"), "1\n1\n1\n0\n")

    def test_short_circuit(self):
        self.assertEqual(run_source('X=0\nIF X<>0 AND 10/X>1 THEN PRINT "y" ELSE PRINT "n"\n'), "n\n")
        self.assertEqual(run_source('X=0\nIF X=0 OR 10/X>1 THEN PRINT "y" ELSE PRINT "n"\n'), "y\n")

    def test_and_or_share_one_level_left_to_right(self):
        self.assertEqual(run_source("PRINT 1 OR 1 AND 0\n"), "0\n")
        self.assertEqual(run_source("PRINT 0 AND 1 OR 1\n"), "1\n")

    def test_not_operator_inverts(self):
        self.assertEqual(run_source("PRINT !(0 OR 0)\nPRINT !5\n"), "1\n0\n")


class BitwiseFunctions(unittest.TestCase):
    def test_doc_examples(self):
        out = run_source('PRINT HTA(AND($5A$,$1B$))\nPRINT HTA(IOR($53$,$1C$))\n'
                         'PRINT HTA(XOR($94$,$AC$))\nPRINT HTA(NOT($74$))\n')
        self.assertEqual(out.split(), ["1A", "5F", "38", "8B"])

    def test_multi_byte(self):
        self.assertEqual(run_source('PRINT HTA(AND($FF00$,$0FF0$))\n').strip(), "0F00")

    def test_length_mismatch_is_error_and_err_branch(self):
        with self.assertRaises(BBxRuntimeError):
            run_source('Z$=AND($5A$,$1B5A$)\n')
        self.assertEqual(run_source('Z$=IOR($5A$,$1B5A$,ERR=9)\nEND\n9 PRINT "err ",ERR\n'), "err 45\n")


if __name__ == "__main__":
    unittest.main()
