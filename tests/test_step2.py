"""Step 2: expressions (Numeric and Logical Operators doc page)."""
import os, sys, unittest
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from bbx_interpreter import BBxRuntimeError, BBxSyntaxError, Interpreter, run_source

def out(s): return run_source(s)

class Ops(unittest.TestCase):
    def test_unary_minus_binds_tighter_than_power(self):
        self.assertEqual(out("PRINT -2^2"), "4\n")
    def test_power_left_to_right(self):
        self.assertEqual(out("PRINT 2^3^2"), "64\n")
    def test_and_or_same_precedence_left_to_right(self):
        self.assertEqual(out("PRINT 1 OR 1 AND 0"), "0\n")
        self.assertEqual(out("PRINT 0 AND 1 OR 1"), "1\n")
    def test_bang_inverts(self):
        self.assertEqual(out("PRINT !0\nPRINT !3"), "1\n0\n")
    def test_not_xor_removed(self):
        with self.assertRaises(Exception):
            out("PRINT 6 XOR 3")
    def test_precision_range(self):
        self.assertEqual(out("PRECISION 0\nPRINT 7/2"), "4\n")
        out("PRECISION 100")
        with self.assertRaises(BBxRuntimeError):
            out("PRECISION 256")
    def test_precision_floating(self):
        self.assertEqual(out("PRECISION -1\nPRINT 1/4"), "0.25\n")

if __name__ == "__main__":
    unittest.main()
