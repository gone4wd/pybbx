"""Syntax changes made to match the BASIS documentation (step 1).

Each test names the documentation page that motivated it.
"""
import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from bbx_interpreter import BBxRuntimeError, BBxSyntaxError, Interpreter, run_source


def out(src, stdin=""):
    return run_source(src, stdin_text=stdin)


class SemicolonSeparator(unittest.TestCase):
    """SWITCH..CASE..SWEND and DEF docs use ';' between statements."""

    def test_doc_style_switch_line(self):
        src = '''FOR N=0 TO 3
SWITCH N
CASE 0
CASE 1; PRINT "one"; BREAK
CASE 2; PRINT "two"; BREAK
CASE DEFAULT; PRINT "other"; BREAK
SWEND
NEXT N
'''
        # CASE 0 has no BREAK, so it falls through into CASE 1 (documented behavior)
        self.assertEqual(out(src), "one\none\ntwo\nother\n")

    def test_semicolon_separates_and_colon_is_not_a_separator(self):
        self.assertEqual(out('A=1; B=2; PRINT A+B'), "3\n")
        with self.assertRaises(BBxSyntaxError):
            Interpreter().load('A=1 : B=2')

    def test_trailing_separator_is_allowed(self):
        self.assertEqual(out('PRINT "x";'), "x\n")

    def test_for_loop_on_one_line(self):
        self.assertEqual(out('FOR I=1 TO 3; PRINT I,; NEXT I; PRINT'), "123\n")

    def test_print_comma_joins_items_and_trailing_comma_suppresses_newline(self):
        self.assertEqual(out('PRINT "a","b"\nPRINT "c",\nPRINT "d"'), "ab\ncd\n")


class CaseDefault(unittest.TestCase):
    SRC = '''SWITCH {v}
CASE 1
PRINT "one"
BREAK
{default}
PRINT "other"
BREAK
SWEND
'''

    def test_case_default(self):
        self.assertEqual(out(self.SRC.format(v=9, default="CASE DEFAULT")), "other\n")
        self.assertEqual(out(self.SRC.format(v=1, default="CASE DEFAULT")), "one\n")

    def test_bare_default_still_accepted_as_extension(self):
        self.assertEqual(out(self.SRC.format(v=9, default="DEFAULT")), "other\n")

    def test_default_before_a_matching_case_runs_first(self):
        src = '''SWITCH 2
CASE DEFAULT
PRINT "d"
BREAK
CASE 2
PRINT "two"
BREAK
SWEND
'''
        # SWITCH page: if CASE DEFAULT appears before a matching value, DEFAULT runs
        self.assertEqual(out(src), "d\n")


class WriteIsPrint(unittest.TestCase):
    """PRINT Verb page: 'PRINT and WRITE verbs are identical'."""

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)

    def run_here(self, src):
        return run_source(src, base_dir=self.tmp.name)

    def test_write_to_console(self):
        self.assertEqual(out('WRITE "hi",1+1'), "hi\n2\n")

    def test_print_and_write_to_text_file(self):
        src = '''SERIAL "t.txt"; OPEN (1)"t.txt"
WRITE (1)"a"
PRINT (1)"b"
CLOSE (1)
OPEN (1)"t.txt"
L: INPUT (1,END=D)X$
PRINT X$,
GOTO L
D: PRINT
'''
        self.assertEqual(self.run_here(src), "ab\n")

    def test_print_to_keyed_file_stores_a_record(self):
        src = '''MKEYED "k.dat",10,0,100; OPEN (1)"k.dat"
PRINT (1,KEY="x")"Ann",5
WRITE (1,KEY="y")"Bob",7
READ (1,KEY="y")N$,V
PRINT N$,V
READ (1,KEY="x")N$,V
PRINT N$,V
'''
        self.assertEqual(self.run_here(src), "Bob7\nAnn5\n")


class PrintRecord(unittest.TestCase):
    """PRINT Verb page: PRINT RECORD{(channelno{options})}{strvar}."""

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)

    def test_print_record_roundtrip(self):
        src = '''DIM R$:"ID:N(3),TAG:C(5)"
MKEYED "r.dat",10,0,100; OPEN (1)"r.dat"
R.ID=7; R.TAG$="abc"
PRINT RECORD (1,KEY="k")R$
READ RECORD (1,KEY="k")Q$
PRINT Q$+"|"
'''
        self.assertEqual(run_source(src, base_dir=self.tmp.name), "  7abc  |\n")

    def test_write_record_still_works(self):
        src = '''MKEYED "r.dat",10,0,100; OPEN (1)"r.dat"
WRITE RECORD (1,KEY="k")"hello"
READ RECORD (1,KEY="k")Q$
PRINT Q$
'''
        self.assertEqual(run_source(src, base_dir=self.tmp.name), "hello\n")


class TemplateFromExpression(unittest.TestCase):
    """String Templates page: DIM A$:B$ where B$ holds the template."""

    def test_template_in_a_variable(self):
        src = '''B$="NAME:C(10),AGE:N(3)"
DIM A$:B$
A.NAME$="Ann"; A.AGE=41
PRINT LEN(A$), A.AGE
'''
        self.assertEqual(out(src), "1341\n")

    def test_template_built_by_concatenation(self):
        src = 'DIM A$:"X:C(2),"+"Y:N(3)"\nA.Y=5\nPRINT A.Y'
        self.assertEqual(out(src), "5\n")

    def test_template_must_be_a_string(self):
        with self.assertRaises(BBxRuntimeError) as cm:
            out("DIM A$:5")
        self.assertEqual(cm.exception.code, 26)

    def test_literal_template_still_works(self):
        self.assertEqual(out('DIM A$:"N:N(4)"\nA.N=9\nPRINT A.N'), "9\n")


class DomOption(unittest.TestCase):
    """Error Trapping Rules: DOM= handles error 11 (missing/duplicate key);
    END= handles 2; both take priority over ERR=."""

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)

    def run_here(self, src):
        return run_source(src, base_dir=self.tmp.name)

    def test_dom_branches_on_missing_key(self):
        src = '''MKEYED "d.dat",10,0,100; OPEN (1)"d.dat"
WRITE (1,KEY="a")"x"
READ (1,KEY="zz",DOM=MISSING)V$
PRINT "found"
STOP
MISSING: PRINT "missing ",ERR
'''
        self.assertEqual(self.run_here(src), "missing 11\n")

    def test_dom_wins_over_err_for_error_11(self):
        src = '''MKEYED "d.dat",10,0,100; OPEN (1)"d.dat"
READ (1,KEY="zz",DOM=D,ERR=E)V$
D: PRINT "dom"
STOP
E: PRINT "err"
'''
        self.assertEqual(self.run_here(src), "dom\n")

    def test_err_still_catches_other_errors(self):
        src = '''READ (9,DOM=D,ERR=E)V$
D: PRINT "dom"
STOP
E: PRINT "err ",ERR
'''
        self.assertEqual(self.run_here(src), "err 14\n")

    def test_end_wins_over_err_for_eof(self):
        src = '''MKEYED "d.dat",10,0,100; OPEN (1)"d.dat"
READ (1,END=EOF,ERR=E)V$
STOP
EOF: PRINT "eof"
STOP
E: PRINT "err"
'''
        self.assertEqual(self.run_here(src), "eof\n")


class RemovedOldSyntax(unittest.TestCase):
    def test_semicolon_between_print_items_is_now_a_statement_separator(self):
        # 'PRINT A;B' used to print AB. In BBx ';' separates statements, so B alone is not valid.
        with self.assertRaises(BBxSyntaxError):
            Interpreter().load('A=1\nB=2\nPRINT A;B')

    def test_input_prompt_takes_a_comma_only(self):
        with self.assertRaises(BBxSyntaxError):
            Interpreter().load('INPUT "x";A')


if __name__ == "__main__":
    unittest.main(verbosity=2)
