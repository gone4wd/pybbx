"""Functions and I/O checked against the BASIS pages (step 3). Each class names its page."""
import os, sys, tempfile, unittest
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from bbx_interpreter import BBxRuntimeError, run_source


def out(s): return run_source(s)


class StrFunctionPage(unittest.TestCase):
    """STR() Function page examples. The page shows '$3,352.30'; the mask is 10 wide and the
    '$' floats to the last blanked position, so the real output keeps one leading space
    (the web page collapses it)."""

    def test_zero_mask(self):
        self.assertEqual(out('PRINT STR(123:"0000")'), "0123\n")

    def test_no_mask(self):
        self.assertEqual(out("PRINT STR(52.3)"), "52.3\n")

    def test_floating_dollar(self):
        self.assertEqual(out('PRINT STR(3352.3:"$##,##0.00")'), " $3,352.30\n")

    def test_string_mask(self):
        self.assertEqual(out('PRINT STR("abcdefg":"XX-XXX-XX")'), "ab-cde-fg\n")

    def test_string_mask_short_source_pads_with_spaces(self):
        self.assertEqual(out('PRINT STR("ab":"XXXX")+"|"'), "ab  |\n")

    def test_string_mask_too_long_is_an_error(self):
        with self.assertRaises(BBxRuntimeError):
            out('PRINT STR("abcde":"XXXX")')

    def test_string_mask_type_mismatch(self):
        with self.assertRaises(BBxRuntimeError):
            out('PRINT STR("W":"0")')

    def test_upper_case_conversion(self):
        self.assertEqual(out('PRINT STR("ab1":"AAZ")'), "AB1\n")


class NumericOutputPage(unittest.TestCase):
    """Numeric Output page: mask character rules."""

    def test_null_mask_is_error_43(self):
        with self.assertRaises(BBxRuntimeError) as cm:
            out('PRINT STR(1:"")')
        self.assertEqual(cm.exception.code, 43)

    def test_value_too_big_is_error_43(self):
        with self.assertRaises(BBxRuntimeError) as cm:
            out('PRINT STR(12345:"###")')
        self.assertEqual(cm.exception.code, 43)

    def test_rounds_to_mask_precision(self):
        self.assertEqual(out('PRINT STR(12.34567:"###0.00")'), "  12.35\n")

    def test_star_first_is_fill_character(self):
        self.assertEqual(out('PRINT STR(5:"*###0")'), "****5\n")

    def test_minus_floats_to_last_blank(self):
        self.assertEqual(out('PRINT STR(-5:"-###0")'), "   -5\n")
        self.assertEqual(out('PRINT STR(5:"-###0")'), "    5\n")

    def test_plus_shows_both_signs(self):
        self.assertEqual(out('PRINT STR(5:"+##0")+"|"+STR(-5:"+##0")'), "  +5|  -5\n")

    def test_parentheses_for_negative(self):
        self.assertEqual(out('PRINT STR(-5:"(##0)")'), "  (5)\n")
        self.assertEqual(out('PRINT STR(5:"(##0)")'), "   5 \n")

    def test_cr_and_dr(self):
        self.assertEqual(out('PRINT STR(-5:"##0CR")+"|"+STR(5:"##0CR")+"|"'), "  5CR|  5  |\n")
        self.assertEqual(out('PRINT STR(-5:"##0DR")+"|"+STR(5:"##0DR")'), "  5CR|  5DR\n")

    def test_comma_is_fill_until_a_digit(self):
        self.assertEqual(out('PRINT STR(5:"#,###")'), "    5\n")
        self.assertEqual(out('PRINT STR(5000:"#,###")'), "5,000\n")

    def test_B_is_a_space(self):
        self.assertEqual(out('PRINT STR(12:"0B0")'), "1 2\n")


class PadPage(unittest.TestCase):
    """PAD() Function page examples (the page collapses the spaces in example 2)."""

    def test_center_with_fill(self):
        self.assertEqual(out('PRINT PAD("A",6,"C","-")'), "--A---\n")

    def test_right(self):
        self.assertEqual(out('PRINT PAD("A",6,"R")'), "     A\n")

    def test_third_argument_not_L_C_R_is_the_pad_character(self):
        self.assertEqual(out('PRINT PAD("A",6,"_")'), "A_____\n")

    def test_left_is_the_default(self):
        self.assertEqual(out('PRINT PAD("A",3)+"|"'), "A  |\n")


class NumPage(unittest.TestCase):
    """NUM() Function page examples."""

    def test_examples(self):
        self.assertEqual(out('PRINT NUM("123.45")\nPRINT NUM(" 34 ")'), "123.45\n34\n")

    def test_invalid_is_error_26(self):
        with self.assertRaises(BBxRuntimeError) as cm:
            out('PRINT NUM("100A")')
        self.assertEqual(cm.exception.code, 26)


class RndPage(unittest.TestCase):
    """RND() Function page."""

    def test_positive_is_integer_below_n(self):
        self.assertEqual(out('FOR I=1 TO 200\nX=RND(5)\nIF X<0 OR X>4 OR X<>INT(X) THEN PRINT "bad"\nNEXT I\nPRINT "ok"'), "ok\n")

    def test_zero_is_fraction(self):
        self.assertEqual(out('X=RND(0); PRINT X>=0 AND X<1'), "1\n")

    def test_negative_seeds_and_returns_fraction(self):
        src = 'A=RND(-392); B=RND(0); C=RND(-392); D=RND(0); PRINT A>=0 AND A<1; PRINT A=C; PRINT B=D'
        self.assertEqual(out(src), "1\n1\n1\n")

    def test_seed_range(self):
        with self.assertRaises(BBxRuntimeError):
            out("X=RND(-40000)")


class SerialMkeyedOpen(unittest.TestCase):
    """SERIAL and MKEYED verb pages; OPEN needs an existing file; MODE is a system option string."""

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)

    def run_here(self, src):
        return run_source(src, base_dir=self.tmp.name)

    def test_open_missing_file_is_error_12(self):
        with self.assertRaises(BBxRuntimeError) as cm:
            self.run_here('OPEN (1)"nope"')
        self.assertEqual(cm.exception.code, 12)

    def test_unsupported_mode_is_error_152(self):
        with self.assertRaises(BBxRuntimeError) as cm:
            self.run_here('SERIAL "a"\nOPEN (1,MODE="W")"a"')
        self.assertEqual(cm.exception.code, 152)

    def test_old_mode_letters_are_gone(self):
        with self.assertRaises(BBxRuntimeError) as cm:
            self.run_here('OPEN (1,MODE="K")"k.dat"')
        self.assertEqual(cm.exception.code, 152)

    def test_serial_with_documented_optional_numbers_and_err(self):
        self.assertEqual(self.run_here('SERIAL "s",100,80,ERR=BAD\nPRINT "made"\nSTOP\nBAD: PRINT "bad"'), "made\n")

    def test_serial_text_roundtrip(self):
        src = '''SERIAL "t"
OPEN (1)"t"
PRINT (1)"one"
PRINT (1)"two"
CLOSE (1)
OPEN (1)"t"
L: INPUT (1,END=D)X$
PRINT X$
GOTO L
D: CLOSE (1)
'''
        self.assertEqual(self.run_here(src), "one\ntwo\n")

    def test_creating_an_existing_file_is_an_error(self):
        with self.assertRaises(BBxRuntimeError):
            self.run_here('SERIAL "x"\nSERIAL "x"')

    def test_mkeyed_example_1_form(self):
        src = 'MKEYED "MYFILE",10,80,1000\nOPEN (1)"MYFILE"\nWRITE (1,KEY="a")"x",1\nREAD (1,KEY="a")A$,B\nPRINT A$,B'
        self.assertEqual(self.run_here(src), "x1\n")

    def test_mkeyed_key_size_is_enforced(self):
        with self.assertRaises(BBxRuntimeError):
            self.run_here('MKEYED "M",3,0,10\nOPEN (1)"M"\nWRITE (1,KEY="toolong")"x"')


class SqliteStorage(unittest.TestCase):
    """Keyed files are SQLite databases (an extension, not the BBx format)."""

    def test_file_is_sqlite_and_readable_by_other_tools(self):
        import sqlite3
        with tempfile.TemporaryDirectory() as d:
            run_source('MKEYED "k",10,0,10\nOPEN (1)"k"\nWRITE (1,KEY="b")"x",2\nWRITE (1,KEY="a")"y",1', base_dir=d)
            rows = sqlite3.connect(os.path.join(d, "k")).execute("SELECT k FROM records ORDER BY k").fetchall()
            self.assertEqual(rows, [("a",), ("b",)])

    def test_writes_are_durable_without_close(self):
        with tempfile.TemporaryDirectory() as d:
            run_source('MKEYED "k",10,0,10\nOPEN (1)"k"\nWRITE (1,KEY="a")"y",1\nSTOP', base_dir=d)
            out2 = run_source('OPEN (1)"k"\nREAD (1,KEY="a")A$,B\nPRINT A$,B', base_dir=d)
            self.assertEqual(out2, "y1\n")

    def test_remove_and_sequential_order(self):
        with tempfile.TemporaryDirectory() as d:
            src = ('MKEYED "k",10,0,10\nOPEN (1)"k"\nWRITE (1,KEY="b")"B"\nWRITE (1,KEY="a")"A"\nWRITE (1,KEY="c")"C"\n'
                   'REMOVE (1,KEY="b")\nL: READ (1,END=D)X$\nPRINT X$,\nGOTO L\nD: PRINT')
            self.assertEqual(run_source(src, base_dir=d), "AC\n")


if __name__ == "__main__":
    unittest.main()
