"""The compiler: BBx source text -> IR tree. The only module that uses ANTLR.

Everything the runtime needs (statement kinds, accessors, token numbers) is in ir.py, so a
program compiled here can be saved with ir.dump and run later by a process that has no
antlr4 installed.
"""

from typing import List

from antlr4 import CommonTokenStream, InputStream
from antlr4.error.ErrorListener import ErrorListener
from antlr4.tree.Tree import TerminalNode

from bbxgen.BBxLexer import BBxLexer
from bbxgen.BBxParser import BBxParser

from . import ir
from .errors import BBxSyntaxError


class _CollectingErrorListener(ErrorListener):
    def __init__(self):
        self.errors: List[str] = []

    def syntaxError(self, recognizer, offendingSymbol, line, column, msg, e):
        self.errors.append(f"line {line}:{column} {msg}")


def parse(source: str):
    """Run the ANTLR parser; returns (parse tree, parser). Raises BBxSyntaxError."""
    if not source.endswith("\n"):
        source += "\n"
    listener = _CollectingErrorListener()
    lexer = BBxLexer(InputStream(source))
    lexer.removeErrorListeners()
    lexer.addErrorListener(listener)
    parser = BBxParser(CommonTokenStream(lexer))
    parser.removeErrorListeners()
    parser.addErrorListener(listener)
    tree = parser.program()
    if listener.errors:
        raise BBxSyntaxError("; ".join(listener.errors[:10]))
    return tree, parser


def _tok(token) -> ir.Tok:
    return ir.Tok(token.text, token.type, token.line)


def _convert(ctx) -> ir.Node:
    cls = ir.node_class(type(ctx).__name__)
    children = []
    for child in ctx.children or ():
        if isinstance(child, TerminalNode):
            children.append(_tok(child.symbol))
        else:
            children.append(_convert(child))
    node = cls(children, _tok(ctx.start) if ctx.start is not None else None)
    for label in cls.labels:
        value = getattr(ctx, label, None)
        if value is not None:
            setattr(node, label, _tok(value))
    return node


def compile_source(source: str) -> ir.Node:
    """Source text -> IR tree. Raises BBxSyntaxError."""
    tree, _ = parse(source)
    return _convert(tree)


def tree_string(source: str) -> str:
    """The ANTLR parse tree as text (for --tree)."""
    tree, parser = parse(source)
    return tree.toStringTree(recog=parser)
