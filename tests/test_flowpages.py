import unittest
from bbx_interpreter import BBxRuntimeError, run_source


class FlowPages(unittest.TestCase):
    def test_on_goto_index_rules(self):
        src = ('FOR K=-1 TO 4\nON K GOTO A,B,C\nA: PRINT "a",\nGOTO N\nB: PRINT "b",\nGOTO N\n'
               'C: PRINT "c",\nN: NEXT K\n')
        self.assertEqual(run_source(src), "aabccc")

    def test_on_non_integer_is_error_41(self):
        with self.assertRaises(BBxRuntimeError) as cm:
            run_source('ON 1.5 GOTO A,B\nA: END\nB: END\n')
        self.assertIn("41", str(cm.exception))

    def test_on_gosub_returns(self):
        self.assertEqual(run_source('ON 1 GOSUB S1,S2\nPRINT "back"\nEND\nS1: PRINT "s1"\nRETURN\nS2: PRINT "s2"\nRETURN\n'),
                         "s2\nback\n")

    def test_exitto_leaves_loops(self):
        self.assertEqual(run_source('FOR I=1 TO 5\nIF I=3 THEN EXITTO DONE\nNEXT I\nDONE: PRINT I\n'), "3\n")
        self.assertEqual(run_source('I=0\nWHILE 1\nI=I+1\nIF I=4 THEN EXITTO OUT\nWEND\nOUT: PRINT I\n'), "4\n")

    def test_restore_and_dread(self):
        src = ('DATA 1,2\n100 DATA 3,4\n200 DATA 5\nDREAD A,B\nRESTORE 100\nDREAD C\n'
               'RESTORE 150\nDREAD D\nRESTORE 0\nDREAD E\nPRINT A+B+C+D+E\n')
        self.assertEqual(run_source(src), "12\n")

    def test_switch_falls_through_until_break(self):
        src = 'SWITCH 1\nCASE 1; PRINT "one",\nCASE 2; PRINT "two",; BREAK\nCASE 3; PRINT "three"\nSWEND\nPRINT\n'
        self.assertEqual(run_source(src), "onetwo\n")


if __name__ == "__main__":
    unittest.main()
