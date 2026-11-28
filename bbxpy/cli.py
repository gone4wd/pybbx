"""Convenience API and command line."""

import os
import sys
from typing import Optional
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
    argv = [a for a in argv if a != "--tree"]
    if not argv:
        print("usage: python bbx_interpreter.py [--tree] program.bbx [- arg ...]", file=sys.stderr)
        return 2
    user_args = argv[1:]
    if user_args[:1] == ["-"]:  # ARGV page: user arguments follow a lone hyphen
        user_args = user_args[1:]
    argv = argv[:1]
    with open(argv[0], encoding="utf-8") as fh:
        source = fh.read()
    interp = Interpreter(base_dir=os.path.dirname(os.path.abspath(argv[0])))
    interp.argv += user_args
    try:
        if show_tree:
            tree, parser = interp.parse(source)
            print(tree.toStringTree(recog=parser))
            return 0
        interp.load(source)
        interp.run()
    except BBxSyntaxError as exc:
        print(f"Syntax error: {exc}", file=sys.stderr)
        return 1
    except BBxRuntimeError as exc:
        print(str(exc), file=sys.stderr)
        return 1
    except KeyboardInterrupt:
        print("\nInterrupted", file=sys.stderr)
        return 130
    return 0
