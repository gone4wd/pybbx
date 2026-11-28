import io
import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from bbx_interpreter import (BBxRuntimeError, BBxSyntaxError, Interpreter,
                             format_mask, run_source)
from decimal import Decimal


def out(src, stdin=""):
    return run_source(src, stdin_text=stdin)


class Expressions(unittest.TestCase):
    def test_precedence_and_parens(self):
        self.assertEqual(out("PRINT 2+3*4\nPRINT (2+3)*4\nPRINT 2^3^2"), "14\n20\n64\n")

    def test_unary_minus_and_power(self):
        self.assertEqual(out("PRINT -2^2\nPRINT 5 - -3"), "4\n8\n")

    def test_decimal_precision(self):
        self.assertEqual(out("PRINT 0.1+0.2\nPRINT 10/3"), "0.3\n3.3333333333333333\n")  # default PRECISION is 16
        self.assertEqual(out("PRECISION 2\nPRINT 10/3"), "3.33\n")
        self.assertEqual(out("PRECISION 4\nPRINT 10/3"), "3.3333\n")

    def test_string_concat_and_compare(self):
        self.assertEqual(out('A$="foo"+"bar"\nPRINT A$\nPRINT A$="foobar"\nPRINT "a"<"b"'),
                         "foobar\n1\n1\n")

    def test_logic_ops(self):
        self.assertEqual(out("PRINT 1 AND 0\nPRINT 1 OR 0\nPRINT !0\nPRINT !5"),
                         "0\n1\n1\n0\n")

    def test_type_mismatch(self):
        with self.assertRaises(BBxRuntimeError) as cm:
            out('PRINT 1+"a"')
        self.assertEqual(cm.exception.code, 26)

    def test_divide_by_zero(self):
        with self.assertRaises(BBxRuntimeError) as cm:
            out("PRINT 1/0")
        self.assertEqual(cm.exception.code, 40)

    def test_integer_variable_rejects_a_fraction(self):
        """Integer Variables page: storing a non-integer in A% is an error (number 41 is my choice)."""
        self.assertEqual(out("I% = 7\nPRINT I%"), "7\n")
        with self.assertRaises(BBxRuntimeError):
            out("I% = 7.9\nPRINT I%")


class Strings(unittest.TestCase):
    def test_substring_read_assign(self):
        src = 'A$="HELLO WORLD"\nPRINT A$(1,5)\nPRINT A$(7)\nA$(1,5)="JELLO"\nPRINT A$'
        self.assertEqual(out(src), "HELLO\nWORLD\nJELLO WORLD\n")

    def test_fixed_length_string(self):
        self.assertEqual(out('DIM A$(5)\nA$="abcdefgh"\nPRINT A$\nA$="ab"\nPRINT A$+"|"'),
                         "abcde\nab   |\n")

    def test_functions(self):
        src = '''PRINT LEN("abc"), UCS("abc"), LCS("ABC"), ASC("A"), CHR(66)
PRINT POS("lo"="hello"), POS("l"="hello",1,2), POS("z"="hello")
PRINT SUB("a-b-c","-","+")
PRINT PAD("ab",5)+"|", PAD("ab",5,"R")+"|", PAD("ab",6,"C","*")
PRINT HTA("AB"), ATH("4142"), DEC(BIN(300,2)), VAL("12.5")+1
'''
        self.assertEqual(out(src),
                         "3ABCabc65B\n440\na+b+c\nab   |   ab|**ab**\n4142AB30013.5\n")

    def test_str_masks(self):
        self.assertEqual(format_mask(Decimal("1234.5"), "#,##0.00"), "1,234.50")
        self.assertEqual(format_mask(Decimal("5"), "#,##0.00"), "    5.00")
        self.assertEqual(format_mask(Decimal("-3.5"), "-##0.00"), "  -3.50")
        self.assertEqual(format_mask(Decimal("0.5"), "###.00"), "   .50")
        with self.assertRaises(__import__("bbx_interpreter").BBxError) as cm:
            format_mask(Decimal("123456"), "###.00")
        self.assertEqual(cm.exception.code, 43)
        self.assertEqual(out('PRINT STR(1234.567:"#,##0.00")'), "1,234.57\n")


class Control(unittest.TestCase):
    def test_for_step_and_nested(self):
        src = "FOR I=1 TO 2\nFOR J=3 TO 1 STEP -1\nPRINT I*10+J,\nNEXT J\nNEXT I\nPRINT"
        self.assertEqual(out(src), "13121123" "2221\n")

    def test_for_body_runs_once_even_when_the_range_is_empty(self):
        """FOR page: the loop test is made at NEXT, so the body always runs at least once."""
        self.assertEqual(out("FOR I=5 TO 1\nPRINT \"x\"\nNEXT I\nPRINT \"done\""), "x\ndone\n")

    def test_while_repeat(self):
        src = "I=0\nWHILE I<3\nI=I+1\nWEND\nPRINT I\nREPEAT\nI=I-1\nUNTIL I<=0\nPRINT I"
        self.assertEqual(out(src), "3\n0\n")

    def test_if_inline_else_and_block(self):
        src = '''X=5
IF X>3 THEN PRINT "big" ELSE PRINT "small"
IF X>9 THEN PRINT "huge" ELSE PRINT "not huge"
IF X=5 THEN
  PRINT "five"
ELSE
  PRINT "other"
ENDIF
IF X=6 THEN
  PRINT "six"
ELSE
  PRINT "not six"
ENDIF
'''
        self.assertEqual(out(src), "big\nnot huge\nfive\nnot six\n")

    def test_switch_with_break_and_fallthrough(self):
        src = '''FOR N=1 TO 4
SWITCH N
CASE 1
PRINT "one"
BREAK
CASE 2
PRINT "two",
CASE 3
PRINT "three"
BREAK
DEFAULT
PRINT "other"
SWEND
NEXT N
'''
        self.assertEqual(out(src), "one\ntwothree\nthree\nother\n")

    def test_break_in_loop_inline_if(self):
        src = "I=0\nWHILE 1\nI=I+1\nIF I=4 THEN BREAK\nWEND\nPRINT I"
        self.assertEqual(out(src), "4\n")

    def test_goto_gosub_labels_and_line_numbers(self):
        src = '''10 GOSUB SUB1
20 GOSUB 100
30 GOTO DONE
SUB1: PRINT "sub1"; RETURN
100 PRINT "line100"
110 RETURN
DONE: PRINT "done"
'''
        self.assertEqual(out(src), "sub1\nline100\ndone\n")

    def test_on_goto_gosub(self):
        src = '''FOR K=1 TO 3
ON K GOTO A,B
PRINT "none",
GOTO NXT
A: PRINT "a",
GOTO NXT
B: PRINT "b",
NXT: NEXT K
PRINT
'''
        # ON page: the index is 0-based and a value past the end takes the last target
        self.assertEqual(out(src), "bbb\n")

    def test_multi_statement_line_and_continuation(self):
        self.assertEqual(out('A=1;B=2;PRINT A+B\nPRINT "x",\\\n"y"'), "3\nxy\n")

    def test_case_insensitive(self):
        self.assertEqual(out('print "hi"; a$="x"; Print A$'), "hi\nx\n")


class Data(unittest.TestCase):
    def test_arrays(self):
        src = "DIM A[3], M[1,2], S$[2]\nA[3]=7\nM[1,2]=9\nS$[0]=\"z\"\nPRINT A[3]+M[1,2], S$[0], A[0]"
        self.assertEqual(out(src), "16z0\n")

    def test_array_bounds(self):
        with self.assertRaises(BBxRuntimeError) as cm:
            out("DIM A[2]\nA[3]=1")
        self.assertEqual(cm.exception.code, 47)

    def test_read_data_restore(self):
        src = 'DATA 1,2,"x"\nREAD A,B,C$\nPRINT A+B,C$\nRESTORE\nREAD Z\nPRINT Z'
        self.assertEqual(out(src), "3x\n1\n")

    def test_out_of_data(self):
        with self.assertRaises(BBxRuntimeError) as cm:
            out("READ A")
        self.assertEqual(cm.exception.code, 46)

    def test_input(self):
        self.assertEqual(out('INPUT "name? ",N$\nINPUT A\nPRINT N$,A*2', "Bob\n21\n"),
                         "name? Bob42\n")

    def test_input_eof_is_trappable(self):
        src = 'SETERR H\nINPUT A$\nPRINT "no"\nH: PRINT ERR'
        self.assertEqual(out(src, ""), "2\n")


class Functions(unittest.TestCase):
    def test_inline_function(self):
        self.assertEqual(out("DEF FNSQ(X)=X*X\nPRINT FNSQ(7)+FNSQ(2)"), "53\n")

    def test_string_function_and_locals(self):
        src = 'X=1\nDEF FNG$(X)="x="+STR(X)\nPRINT FNG$(5)\nPRINT X'
        self.assertEqual(out(src), "x=5\n1\n")

    def test_block_function_with_recursion(self):
        src = '''DEF FNFACT(N)
  IF N<=1 THEN RETURN 1
  RETURN N*FNFACT(N-1)
FNEND
PRINT FNFACT(5)
PRINT FNFACT(6)
'''
        self.assertEqual(out(src), "120\n720\n")

    def test_function_error_trapped_at_top(self):
        src = 'SETERR H\nDEF FNBAD(X)=1/X\nPRINT FNBAD(0)\nH: PRINT ERR'
        self.assertEqual(out(src), "40\n")

    def test_math(self):
        self.assertEqual(out("PRINT INT(3.7), INT(-3.7), ABS(-2), SGN(-9), MOD(7,3), MIN(4,2,8), MAX(4,2,8)"),
                         "3-32-1128\n")
        self.assertEqual(out("PRINT SQR(16), ROUND(2.675,2), FPT(5.25)"), "42.680.25\n")

    def test_rnd_is_seedable(self):
        a = out("X=RND(-5)\nPRINT RND(1000)")
        b = out("X=RND(-5)\nPRINT RND(1000)")
        self.assertEqual(a, b)

    def test_tab(self):
        self.assertEqual(out('PRINT "a",TAB(5),"b"'), "a    b\n")


class Errors(unittest.TestCase):
    def test_untrapped_error_reports_line(self):
        with self.assertRaises(BBxRuntimeError) as cm:
            out('PRINT "ok"\nPRINT 1/0')
        self.assertEqual(cm.exception.line, 2)

    def test_seterr_retry(self):
        src = '''SETERR FIX
D=0
PRINT 10/D
PRINT "end"
STOP
FIX: PRINT "err ",ERR," ",ERRMES(ERR)
D=5
SETERR 0
RETRY
'''
        self.assertEqual(out(src), "err 40 Division by zero\n2\nend\n")

    def test_syntax_errors(self):
        for bad in ["PRINT )", "FOR I=1 TO 3", "NEXT I", "WHILE 1", "ENDIF",
                    "IF 1 THEN FOR I=1 TO 2", "BREAK"]:
            with self.assertRaises(BBxSyntaxError, msg=bad):
                Interpreter().load(bad)

    def test_unknown_label(self):
        with self.assertRaises(BBxRuntimeError) as cm:
            out("GOTO NOWHERE")
        self.assertEqual(cm.exception.code, 20)


class Files(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)

    def run_here(self, src, stdin=""):
        return run_source(src, stdin_text=stdin, base_dir=self.tmp.name)

    def test_text_file_roundtrip_and_eof_branch(self):
        src = '''SERIAL "t.txt"; OPEN (1)"t.txt"
PRINT (1)"alpha"
PRINT (1)"beta"
CLOSE (1)
OPEN (2)"t.txt"
LOOP: INPUT (2,END=DONE)L$
PRINT "got ",L$
GOTO LOOP
DONE: CLOSE (2)
'''
        self.assertEqual(self.run_here(src), "got alpha\ngot beta\n")

    def test_missing_file_err_branch(self):
        src = 'OPEN (1,ERR=NOFILE)"nope.txt"\nPRINT "opened"\nSTOP\nNOFILE: PRINT ERR'
        self.assertEqual(self.run_here(src), "12\n")

    def test_keyed_file_persists_between_runs(self):
        write = '''MKEYED "cust.dat",10,0,100; OPEN (3)"cust.dat"
WRITE (3,KEY="002")"Bob",250.5
WRITE (3,KEY="001")"Alice",100
CLOSE (3)
'''
        read = '''OPEN (3)"cust.dat"
READ (3,KEY="002")N$,B
PRINT N$," ",B
READ (3,KEY="009",ERR=MISS)X$
PRINT "found"
MISS: PRINT "miss ",ERR
REMOVE (3,KEY="001")
READ (3,KEY="001",ERR=GONE)X$
PRINT "still there"
GONE: PRINT "gone ",ERR
READ (3,END=EOF)A$
PRINT "more"
EOF: PRINT "eof"
CLOSE (3)
'''
        self.run_here(write)
        self.assertEqual(self.run_here(read), "Bob 250.5\nmiss 11\ngone 11\neof\n")

    def test_sequential_keyed_read_order(self):
        src = '''MKEYED "k.dat",10,0,100; OPEN (1)"k.dat"
WRITE (1,KEY="b")"B"
WRITE (1,KEY="a")"A"
WRITE (1,KEY="c")"C"
LOOP: READ (1,END=DONE)V$
PRINT V$,
GOTO LOOP
DONE: PRINT
'''
        self.assertEqual(self.run_here(src), "ABC\n")

    def test_closed_channel_error(self):
        with self.assertRaises(BBxRuntimeError) as cm:
            self.run_here('PRINT (7)"x"')
        self.assertEqual(cm.exception.code, 14)


if __name__ == "__main__":
    unittest.main(verbosity=2)
