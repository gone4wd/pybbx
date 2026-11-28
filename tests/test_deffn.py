import unittest
from bbx_interpreter import BBxRuntimeError, run_source


class DefFn(unittest.TestCase):
    def test_single_and_multi_line(self):
        self.assertEqual(run_source('DEF FNA(Z)=Z*5\nPRINT FNA(4)\n'), "20\n")
        src = 'DEF FNGCF(X,Y)\nWHILE X<>0\nT=X; X=MOD(Y,X); Y=T\nWEND\nRETURN Y\nFNEND\nPRINT FNGCF(12,18)\n'
        self.assertEqual(run_source(src), "6\n")

    def test_string_function_slices(self):
        src = 'DEF FNDATE$(X$)=X$(1,2)+"/"+X$(3,2)+"/"+X$(5,2)\nPRINT FNDATE$("091596")\n'
        self.assertEqual(run_source(src), "09/15/96\n")

    def test_fnend_reached_is_error_24(self):
        with self.assertRaises(BBxRuntimeError) as cm:
            run_source('DEF FNB(X)\nIF X>0 THEN RETURN 1\nFNEND\nPRINT FNB(0)\n')
        self.assertIn("24", str(cm.exception))

    def test_fnerr_raises_at_call(self):
        src = ('SETERR H\nDEF FNB(X)\nIF X<0 THEN FNERR 41\nRETURN X\nFNEND\n'
               'PRINT FNB(-1)\nEND\nH: PRINT "err ",ERR\n')
        self.assertEqual(run_source(src), "err 41\n")

    def test_wrong_argument_type_and_count(self):
        for call in ('FNA("x")', 'FNA(1,2)'):
            with self.assertRaises(BBxRuntimeError):
                run_source(f'DEF FNA(Z)=Z*5\nY={call}\n')


if __name__ == "__main__":
    unittest.main()
