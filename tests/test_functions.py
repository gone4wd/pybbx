import unittest
from bbx_interpreter import BBxRuntimeError, run_source


def out(expr):
    return run_source(f"PRINT {expr}\n")


class PageFunctions(unittest.TestCase):
    def test_fill_page_examples(self):
        self.assertEqual(out('FILL(10,"#")'), "##########\n")
        self.assertEqual(out('FILL(15,"ABCD")'), "ABCDABCDABCDABC\n")
        self.assertEqual(out('"["+FILL(3)+"]"'), "[   ]\n")

    def test_swap_table(self):
        table = {0: "01234567", 1: "10325476", 2: "23016745", 3: "32107654",
                 4: "45670123", 5: "54761032", 6: "67452301", 7: "76543210"}
        for opt, want in table.items():
            self.assertEqual(out(f'SWAP("01234567",CHR({opt}))'), want + "\n", opt)

    def test_swap_leaves_partial_block(self):
        self.assertEqual(out('SWAP("012",CHR(1))'), "102\n")

    def test_pck_upk_page_example(self):
        self.assertEqual(out('LEN(PCK(12345678,4))'), "4\n")
        self.assertEqual(out('UPK(PCK(12345678,4))'), "12345678\n")
        self.assertEqual(out('UPK(PCK(-42,3))'), "-42\n")

    def test_pck_order_and_overflow(self):
        self.assertEqual(out('PCK(-2,3)>PCK(-1,3)'), "1\n")
        self.assertEqual(out('PCK(1,3)>PCK(-1,3)'), "0\n")  # negatives sort above positives
        self.assertEqual(out('UPK(PCK(123456,2))'), "3456\n")  # excess left digits discarded
        with self.assertRaises(BBxRuntimeError):
            out('PCK(1,7)')

    def test_ssort_records(self):
        self.assertEqual(out('SSORT("DDDAAABBBCCC",3)'), "AAABBBCCCDDD\n")

    def test_crc_chunking_rule(self):
        src = 'A$="NOW IS "\nB$="THE TIME"\nPRINT CRC(A$+B$)=CRC(B$,CRC(A$))\nPRINT LEN(CRC(A$))\n'
        self.assertEqual(run_source(src), "1\n2\n")

    def test_crc_known_value(self):
        # CRC-16/ARC of "123456789" is 0xBB3D
        self.assertEqual(out('HTA(CRC("123456789"))'), "BB3D\n")

    def test_cvs_codes(self):
        self.assertEqual(out('CVS("    123",1)'), "123\n")
        self.assertEqual(out('"["+CVS("  ab  ",5)+"]"'), "[AB  ]\n")
        self.assertEqual(out('CVS("a   b    c",32)'), "a b c\n")
        self.assertEqual(out('CVS("AbC",8)'), "abc\n")

    def test_argv_argc(self):
        from bbxpy.interpreter import Interpreter
        import io
        it = Interpreter(stdin=io.StringIO(""), stdout=io.StringIO())
        it.argv += ["1", "My Company"]
        it.load('PRINT ARGC,ARGV(1),ARGV(2)\n')
        it.run()
        self.assertEqual(it.out.getvalue(), "31My Company\n")

    def test_function_err_branch(self):
        self.assertEqual(run_source('X$=FILL(-1,ERR=H)\nEND\nH: PRINT ERR\n'), "45\n")


if __name__ == "__main__":
    unittest.main()
