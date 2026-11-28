"""Everyday-result fixes from GAPS.md (FOR, WRITE, output masks, FI, quote escape, '?')."""
import os, sys, unittest
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from bbx_interpreter import BBxSyntaxError, Interpreter, run_source


def out(s): return run_source(s)


class ForNext(unittest.TestCase):
    """FOR page: the test is made at NEXT; the body runs at least once."""

    def test_empty_range_runs_once(self):
        self.assertEqual(out("FOR I=5 TO 1\nPRINT I\nNEXT I"), "5\n")

    def test_counting_up_and_down(self):
        self.assertEqual(out("FOR I=1 TO 3\nPRINT I,\nNEXT I\nPRINT"), "123\n")
        self.assertEqual(out("FOR I=3 TO 1 STEP -1\nPRINT I,\nNEXT I\nPRINT"), "321\n")

    def test_step_two_matches_the_page(self):
        self.assertEqual(out("C=0\nFOR N=1 TO 100 STEP 2\nC=C+1\nNEXT N\nPRINT C"), "50\n")


class WriteVerb(unittest.TestCase):
    """WRITE page: WRITE ends every field with a linefeed; PRINT only the list."""

    def test_write_linefeed_after_each_field(self):
        self.assertEqual(out('WRITE "a","b",3'), "a\nb\n3\n")

    def test_print_one_linefeed(self):
        self.assertEqual(out('PRINT "a","b",3'), "ab3\n")

    def test_print_trailing_comma_suppresses_linefeed(self):
        self.assertEqual(out('PRINT "a",\nPRINT "b"'), "ab\n")


class OutputMasks(unittest.TestCase):
    """WRITE page: items may be num:mask or string:mask."""

    def test_numeric_mask(self):
        self.assertEqual(out('PRINT 3352.3:"$##,##0.00"'), " $3,352.30\n")

    def test_string_mask(self):
        self.assertEqual(out('PRINT "abcdefg":"XX-XXX-XX"'), "ab-cde-fg\n")

    def test_mask_inside_a_list(self):
        self.assertEqual(out('A=5\nPRINT "[",A:"000","]"'), "[005]\n")

    def test_mask_in_write(self):
        self.assertEqual(out('WRITE 7:"00"'), "07\n")

    def test_colon_is_no_longer_a_statement_separator(self):
        with self.assertRaises(BBxSyntaxError):
            Interpreter().load('A=1 : B=2')


class Spellings(unittest.TestCase):
    def test_fi_closes_an_if_early(self):
        """IF page: FI ends the IF so the rest of the line is unconditional."""
        self.assertEqual(out('X=0\nIF X THEN PRINT "yes" FI; PRINT "always"'), "always\n")
        self.assertEqual(out('X=1\nIF X THEN PRINT "yes" FI; PRINT "always"'), "yes\nalways\n")

    def test_question_mark_is_print(self):
        self.assertEqual(out('A=50\n?A'), "50\n")

    def test_doubled_quote_is_one_quote(self):
        """Strings page: "The "" is a funny character"."""
        self.assertEqual(out('PRINT "The "" is a funny character"'), 'The " is a funny character\n')

    def test_doubled_quote_in_data_and_prompt(self):
        self.assertEqual(out('DATA "a""b"\nREAD X$\nPRINT X$'), 'a"b\n')


if __name__ == "__main__":
    unittest.main()
