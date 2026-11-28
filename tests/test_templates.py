import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from bbx_interpreter import BBxRuntimeError, run_source


def out(src, stdin=""):
    return run_source(src, stdin_text=stdin)


TPL = 'DIM R$:"NAME:C(8),AGE:N(3),BAL:N(8.2)"\n'


class Templates(unittest.TestCase):
    def test_fields_and_record_layout(self):
        src = TPL + '''R.NAME$="Ann"
R.AGE=41
R.BAL=1234.5
PRINT "[",R$,"]"
PRINT "[",R.NAME$,"]",R.AGE,R.BAL
PRINT LEN(R$)
'''
        self.assertEqual(out(src), "[Ann      41 1234.50]\n[Ann     ]411234.5\n19\n")

    def test_truncation_and_blank_numeric(self):
        src = TPL + 'R.NAME$="abcdefghijk"\nPRINT R.NAME$\nPRINT R.AGE+1'
        self.assertEqual(out(src), "abcdefgh\n1\n")

    def test_decimals_round(self):
        self.assertEqual(out(TPL + "R.BAL=2.345\nPRINT R.BAL"), "2.35\n")

    def test_numeric_overflow(self):
        with self.assertRaises(BBxRuntimeError) as cm:
            out(TPL + "R.AGE=1000")
        self.assertEqual(cm.exception.code, 45)

    def test_wrong_suffix_and_unknown_field(self):
        cases = [("R.NAME=1", 26), ('R.AGE$="x"', 26), ("R.NOPE=1", 48), ("Q.AGE=1", 48)]
        for bad, code in cases:
            with self.assertRaises(BBxRuntimeError, msg=bad) as cm:
                out(TPL + bad)
            self.assertEqual(cm.exception.code, code, bad)

    def test_bad_template_specs(self):
        for spec in ["A:X(3)", "A:C(0)", "A:C(3.1)", "A:N(3.3)", "A:C(3),A:N(2)"]:
            with self.assertRaises(BBxRuntimeError, msg=spec) as cm:
                out('DIM R$:"%s"' % spec)
            self.assertEqual(cm.exception.code, 45, spec)

    def test_field_in_input_read_and_mask(self):
        src = TPL + '''INPUT R.NAME$
INPUT R.AGE
DATA 99.5
READ R.BAL
PRINT TRIM(R.NAME$),",",R.AGE*2,",",STR(R.BAL:"$#,##0.00")
'''
        self.assertEqual(out(src, "Bob\n30\n"), "Bob,60,   $99.50\n")

    def test_template_replaced_by_redim(self):
        src = 'DIM R$:"A:C(2)"\nDIM R$:"B:N(4)"\nR.B=7\nPRINT R$+"|"'
        self.assertEqual(out(src), "   7|\n")


class RecordIO(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)

    def run_here(self, src):
        return run_source(src, base_dir=self.tmp.name)

    def test_keyed_records_persist_and_read_back(self):
        tpl = 'DIM R$:"NAME:C(10),BAL:N(8.2)"\n'
        self.run_here(tpl + '''MKEYED "c.dat",10,0,100; OPEN (1)"c.dat"
R.NAME$="Alice" : R.BAL=100.25
WRITE RECORD (1,KEY="A1")R$
R.NAME$="Bob" : R.BAL=7
WRITE RECORD (1,KEY="B2")R$
CLOSE (1)
''')
        got = self.run_here(tpl + '''OPEN (1)"c.dat"
READ RECORD (1,KEY="B2")R$
PRINT TRIM(R.NAME$)," ",R.BAL
READ RECORD (1,END=DONE)R$
PRINT "unexpected"
DONE: READ RECORD (1,KEY="ZZ",ERR=MISS)R$
MISS: PRINT "err ",ERR
CLOSE (1)
''')
        self.assertEqual(got, "Bob 7\nerr 11\n")

    def test_sequential_record_order(self):
        src = '''DIM R$:"V:C(3)"
MKEYED "k.dat",10,0,100; OPEN (1)"k.dat"
FOR I=3 TO 1 STEP -1
R.V$=STR(I)
WRITE RECORD (1,KEY=STR(I))R$
NEXT I
L: READ RECORD (1,END=D)R$
PRINT TRIM(R.V$),
GOTO L
D: PRINT
'''
        self.assertEqual(self.run_here(src), "123\n")

    def test_text_file_records(self):
        src = '''DIM R$:"ID:N(3),TAG:C(5)"
SERIAL "r.txt"; OPEN (1)"r.txt"
R.ID=5 : R.TAG$="x"
WRITE RECORD (1)R$
CLOSE (1)
OPEN (1)"r.txt"
R$=""
READ RECORD (1)R$
PRINT R.ID,"/",TRIM(R.TAG$)
CLOSE (1)
'''
        self.assertEqual(self.run_here(src), "5/x\n")

    def test_read_record_of_field_list_record_is_error(self):
        src = '''MKEYED "m.dat",10,0,100; OPEN (1)"m.dat"
WRITE (1,KEY="a")"x",1
READ RECORD (1,KEY="a")A$
'''
        with self.assertRaises(BBxRuntimeError) as cm:
            self.run_here(src)
        self.assertEqual(cm.exception.code, 26)


if __name__ == "__main__":
    unittest.main(verbosity=2)
