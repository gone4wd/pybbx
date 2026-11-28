"""The compiler/runtime split: compiled programs run without ANTLR, and behave the same."""
import io
import os
import subprocess
import sys
import tempfile
import unittest

from bbxpy import Interpreter, ir
from bbxpy.compiler import compile_source

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = 'X=1+2\nPRINT "SUM ",X\nFOR I=1 TO 3\nPRINT I\nNEXT I\nIF 1 THEN PRINT "yes" ELSE PRINT "no" FI\n'


class CompiledTests(unittest.TestCase):
    def run_tree(self, tree):
        out = io.StringIO()
        it = Interpreter(stdin=io.StringIO(""), stdout=out)
        it.load_tree(tree)
        it.run()
        return out.getvalue()

    def test_roundtrip_gives_same_output(self):
        tree = compile_source(SRC)
        buf = io.BytesIO()
        ir.dump(tree, buf)
        buf.seek(0)
        self.assertEqual(self.run_tree(ir.load(buf)), self.run_tree(tree))
        self.assertIn("SUM 3", self.run_tree(tree))

    def test_tree_has_no_antlr_objects(self):
        def walk(n):
            self.assertNotIn("antlr4", type(n).__module__)
            for c in getattr(n, "children", []):
                walk(c)
        walk(compile_source(SRC))

    def test_not_a_compiled_file(self):
        with self.assertRaises(ValueError):
            ir.load(io.BytesIO(b"hello"))

    def test_damaged_file(self):
        buf = io.BytesIO()
        ir.dump(compile_source(SRC), buf)
        with self.assertRaises(ValueError):
            ir.load(io.BytesIO(buf.getvalue()[:40]))

    def test_unpickler_refuses_foreign_classes(self):
        import pickle
        bad = ir.MAGIC + pickle.dumps(os.system, protocol=4)
        with self.assertRaises(ValueError):
            ir.load(io.BytesIO(bad))

    def test_runtime_runs_without_antlr_installed(self):
        d = tempfile.mkdtemp()
        prog = os.path.join(d, "p.bbx")
        with open(prog, "w") as fh:
            fh.write(SRC)
        bbc = os.path.join(d, "p.bbc")
        r = subprocess.run([sys.executable, os.path.join(ROOT, "bbx_interpreter.py"), "--compile", prog, bbc],
                           capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stderr)
        blocker = ("import sys\n"
                   "class B:\n"
                   "    def find_spec(self, name, path=None, target=None):\n"
                   "        if name.split('.')[0] in ('antlr4', 'bbxgen'):\n"
                   "            raise ImportError('blocked ' + name)\n"
                   "sys.meta_path.insert(0, B())\n"
                   "sys.argv = ['x', %r]\n"
                   "sys.path.insert(0, %r)\n"
                   "from bbxpy import main\n"
                   "sys.exit(main())\n") % (bbc, ROOT)
        r = subprocess.run([sys.executable, "-c", blocker], capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn("SUM 3", r.stdout)
        self.assertIn("yes", r.stdout)

    def test_call_runs_compiled_program(self):
        d = tempfile.mkdtemp()
        with open(os.path.join(d, "sub.bbc"), "wb") as fh:
            ir.dump(compile_source('ENTER A$\nPRINT "hi ",A$\nEXIT\n'), fh)
        out = io.StringIO()
        it = Interpreter(stdin=io.StringIO(""), stdout=out, base_dir=d)
        it.load('CALL "sub.bbc","bob"\n')
        it.run()
        self.assertIn("hi bob", out.getvalue())


if __name__ == "__main__":
    unittest.main()
