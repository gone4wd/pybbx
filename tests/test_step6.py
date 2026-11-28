"""Documented spellings the grammar now accepts (GAPS.md section 2)."""
import os, sys, io, unittest
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from bbx_interpreter import BBxRuntimeError, BBxSyntaxError, Interpreter, run_source


def out(s): return run_source(s)


class HexStrings(unittest.TestCase):
    """Strings page: $50524F2F35$ equals "PRO/5"; $$ is the null string."""

    def test_hex_constant(self):
        self.assertEqual(out('PRINT $50524F2F35$'), "PRO/5\n")
        self.assertEqual(out('PRINT $50524f2f35$="PRO/5"'), "1\n")

    def test_null_hex_string(self):
        self.assertEqual(out('PRINT LEN($$)'), "0\n")

    def test_odd_digit_count_is_an_error(self):
        with self.assertRaises(BBxRuntimeError):
            out('PRINT $505$')

    def test_dollar_suffix_names_are_unaffected(self):
        self.assertEqual(out('A$="x"\nPRINT A$'), "x\n")


class NumericConstants(unittest.TestCase):
    """Numeric constants page: exponents like 3.14E-2, a leading + - or ."""

    def test_exponent(self):
        self.assertEqual(out('PRECISION 4\nPRINT 3.14E-2'), "0.0314\n")
        self.assertEqual(out('PRINT 1e3+1'), "1001\n")

    def test_leading_point_and_sign(self):
        self.assertEqual(out('PRINT .5+(-2)+(+1)'), "-0.5\n")

    def test_data_with_exponent(self):
        self.assertEqual(out('DATA 2E2\nREAD X\nPRINT X'), "200\n")


class Mnemonics(unittest.TestCase):
    """Strings page: 2-16 characters from A-Z, 0-9 and _, optionally with a parameter list."""

    def test_parameters_are_accepted_and_evaluated(self):
        self.assertEqual(out("PRINT 'BOX'(10,12,4,4),\"ok\""), "ok\n")
        self.assertEqual(out("PRINT 'FONT'(\"pica\"),\"ok\""), "ok\n")

    def test_digits_and_underscores_in_names(self):
        self.assertEqual(out("PRINT 'CLR_2',\"ok\""), "ok\n")

    def test_error_in_a_parameter_is_reported(self):
        with self.assertRaises(BBxRuntimeError):
            out("PRINT 'BOX'(1/0)")


class AtPositioning(unittest.TestCase):
    """WRITE/INPUT pages: @(col{,row})."""

    def test_column_only_pads_on_the_current_line(self):
        self.assertEqual(out('PRINT "ab",@(5),"c"'), "ab   c\n")

    def test_row_and_column_do_nothing_when_not_a_terminal(self):
        self.assertEqual(out('PRINT @(0,21),"x"'), "x\n")

    def test_row_and_column_move_the_cursor_on_a_terminal(self):
        class Tty(io.StringIO):
            def isatty(self): return True
        buf = Tty()
        interp = Interpreter(stdout=buf)
        interp.load('PRINT @(2,3),"x"')
        interp.run()
        self.assertEqual(buf.getvalue(), "\x1b[4;3Hx\n")

    def test_input_prompt_with_position_and_mnemonic(self):
        interp = Interpreter(stdin=io.StringIO("Bob\n"), stdout=io.StringIO())
        interp.load('INPUT @(0),"Name: ",N$\nPRINT N$')
        interp.run()
        self.assertEqual(interp.out.getvalue(), "Name: Bob\n")

    def test_input_prompt_with_several_items(self):
        interp = Interpreter(stdin=io.StringIO("7\n"), stdout=io.StringIO())
        interp.load("INPUT 'CL','XX_YY',\"n=\",N\nPRINT N")
        interp.run()
        self.assertEqual(interp.out.getvalue(), "n=7\n")


class DimForms(unittest.TestCase):
    """DIM page."""

    def test_lower_and_upper_bounds(self):
        src = 'DIM B[-5:20,100]\nB[-3,50]=7\nPRINT B[-3,50]'
        self.assertEqual(out(src), "7\n")

    def test_index_below_the_lower_bound_is_an_error(self):
        with self.assertRaises(BBxRuntimeError):
            out('DIM B[-5:20]\nB[-6]=1')

    def test_default_lower_bound_is_zero(self):
        with self.assertRaises(BBxRuntimeError):
            out('DIM A[10,3]\nA[-1,0]=1')
        self.assertEqual(out('DIM A[10,3]\nA[10,3]=4\nPRINT A[10,3]'), "4\n")

    def test_at_most_three_dimensions(self):
        self.assertEqual(out('DIM X[5,5,5]\nX[5,5,5]=1\nPRINT X[5,5,5]'), "1\n")
        with self.assertRaises(BBxRuntimeError):
            out('DIM X[1,1,1,1]')

    def test_string_array_elements_start_with_fill(self):
        self.assertEqual(out('DIM ARRAY$[10:20](10,"*")\nPRINT ARRAY$[15]'), "**********\n")

    def test_string_array_elements_default_empty(self):
        self.assertEqual(out('DIM S$[3]\nPRINT LEN(S$[2])'), "0\n")

    def test_simple_string_fill(self):
        """DIM A$(5,"*") gives the same result as LET A$="*****"."""
        self.assertEqual(out('DIM A$(5,"*")\nPRINT A$'), "*****\n")
        self.assertEqual(out('DIM B$(3)\nPRINT B$+"|"'), "   |\n")

    def test_combined_example_from_the_page(self):
        self.assertEqual(out('DIM B$(9),X[2,3],A$(9,"A")\nPRINT A$'), "AAAAAAAAA\n")

    def test_redim_replaces_an_array(self):
        self.assertEqual(out('DIM A[2]\nA[2]=5\nDIM A[3]\nPRINT A[2]'), "0\n")


class ParenthesesForNumericArrays(unittest.TestCase):
    """Numeric constants page: parentheses accepted for porting."""

    def test_dim_read_and_write_with_parentheses(self):
        self.assertEqual(out('DIM A(3)\nA(2)=9\nPRINT A(2)+A[2]'), "18\n")

    def test_string_substrings_still_use_parentheses(self):
        self.assertEqual(out('A$="hello"\nPRINT A$(2,3)'), "ell\n")


if __name__ == "__main__":
    unittest.main()
