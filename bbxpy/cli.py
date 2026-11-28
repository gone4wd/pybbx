"""Convenience API and command line."""

import io
import os
import sys
from typing import Optional
from . import ir
from .errors import BBxSyntaxError, BBxRuntimeError
from .interpreter import Interpreter


def run_source(source: str, stdin_text: str = "", base_dir: Optional[str] = None) -> str:
    """Run a program and return everything it printed."""
    import io
    out = io.StringIO()
    interp = Interpreter(stdin=io.StringIO(stdin_text), stdout=out, base_dir=base_dir)
    interp.load(source)
    interp.run()
    return out.getvalue()


def main(argv: Optional[list] = None) -> int:
    argv = list(sys.argv[1:] if argv is None else argv)
    show_tree = "--tree" in argv
    compile_only = "--compile" in argv
    argv = [a for a in argv if a not in ("--tree", "--compile")]
    if not argv:
        print("usage: python bbx_interpreter.py [--tree] program.bbx [- arg ...]\n"
              "       python bbx_interpreter.py --compile program.bbx [out.bbc]\n"
              "       python bbx_interpreter.py program.bbc [- arg ...]", file=sys.stderr)
        return 2
    user_args = argv[1:]
    if user_args[:1] == ["-"]:  # ARGV page: user arguments follow a lone hyphen
        user_args = user_args[1:]
    argv = argv[:1]
    with open(argv[0], "rb") as fh:
        raw = fh.read()
    compiled = raw.startswith(ir.MAGIC)
    source = "" if compiled else raw.decode("utf-8")
    interp = Interpreter(base_dir=os.path.dirname(os.path.abspath(argv[0])))
    interp.argv += user_args
    try:
        if show_tree:
            from .compiler import tree_string
            print(tree_string(source))
            return 0
        if compile_only:
            out = user_args[0] if user_args else os.path.splitext(argv[0])[0] + ".bbc"
            with open(out, "wb") as fh:
                ir.dump(interp.compile(source), fh)
            return 0
        if compiled:
            interp.load_tree(ir.load(io.BytesIO(raw)))
        else:
            interp.load(source)
        interp.run()
    except BBxSyntaxError as exc:
        print(f"Syntax error: {exc}", file=sys.stderr)
        return 1
    except ValueError as exc:
        print(str(exc), file=sys.stderr)
        return 1
    except BBxRuntimeError as exc:
        print(str(exc), file=sys.stderr)
        return 1
    except KeyboardInterrupt:
        print("\nInterrupted", file=sys.stderr)
        return 130
    return 0
