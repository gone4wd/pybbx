"""The intermediate representation the runtime executes.

The compiler (compiler.py, the only module that uses ANTLR) turns source text into a tree of
these plain Python objects. Node classes carry the same names and accessors as the ANTLR
context classes (`IfBlockStmtContext`, `ctx.expr()`, `ctx.IDENT()`, `ctx.op`), generated from
ir_schema.py, so the runtime reads the tree the same way but never imports antlr4. The tree can
be pickled (see dump/load) so a program is compiled once and run later.
"""

import pickle
import sys

from .ir_schema import CLASSES, TOKENS


class Tok:
    """A terminal: token text, its type number and source line."""
    __slots__ = ("text", "type", "line")

    def __init__(self, text: str, type_: int, line: int):
        self.text, self.type, self.line = text, type_, line

    def getText(self) -> str:
        return self.text

    def __repr__(self):
        return f"Tok({self.text!r})"


class Node:
    """A parse-rule node. `children` mixes Node and Tok in source order."""
    __slots__ = ("children", "start", "__dict__")
    kind = "Node"

    def __init__(self, children, start):
        self.children = children
        self.start = start

    def getText(self) -> str:
        return "".join(c.getText() for c in self.children)

    def getChild(self, i: int):
        return self.children[i] if 0 <= i < len(self.children) else None

    def getChildren(self):
        return iter(self.children)

    def getChildCount(self) -> int:
        return len(self.children)

    def accept(self, visitor):
        fn = getattr(visitor, "visit" + self.kind, None)
        return fn(self) if fn is not None else visitor.visitChildren(self)

    def __getstate__(self):
        return (self.children, self.start, dict(self.__dict__))

    def __setstate__(self, state):
        self.children, self.start, extra = state
        self.__dict__.update(extra)

    def __repr__(self):
        return f"{type(self).__name__}({self.getText()!r})"


class Visitor:
    """Dispatch to `visitX` by node kind; the default visits the children."""

    def visit(self, node):
        return node.accept(self)

    def visitChildren(self, node):
        result = None
        for child in node.children:
            if isinstance(child, Node):
                result = child.accept(self)
        return result


def _token_accessor(name: str, type_: int, many: bool):
    if many:
        def accessor(self, i=None):
            found = [c for c in self.children if isinstance(c, Tok) and c.type == type_]
            if i is None:
                return found
            return found[i] if 0 <= i < len(found) else None
    else:
        def accessor(self):
            for c in self.children:
                if isinstance(c, Tok) and c.type == type_:
                    return c
            return None
    accessor.__name__ = name
    return accessor


def _rule_accessor(name: str, target: str, many: bool):
    def matching(self):
        cls = _classes[target]
        return [c for c in self.children if isinstance(c, cls)]
    if many:
        def accessor(self, i=None):
            found = matching(self)
            if i is None:
                return found
            return found[i] if 0 <= i < len(found) else None
    else:
        def accessor(self):
            found = matching(self)
            return found[0] if found else None
    accessor.__name__ = name
    return accessor


_classes = {}


def _build():
    pending = dict(CLASSES)

    def make(name):
        if name in _classes:
            return _classes[name]
        info = pending[name]
        base = make(info["base"]) if info["base"] else Node
        ns = {"kind": name[:-len("Context")], "__slots__": (), "labels": tuple(info["labels"])}
        for tok, many in info["tokens"].items():
            ns[tok] = _token_accessor(tok, TOKENS[tok], many)
        for rule, (target, many) in info["rules"].items():
            ns[rule] = _rule_accessor(rule, target, many)
        cls = type(name, (base,), ns)
        cls.__module__ = __name__
        _classes[name] = cls
        return cls

    for n in pending:
        make(n)


_build()


class _Namespace:
    """`P.StatementContext`, `P.PLUS` ...: node classes and token numbers in one place."""


P = _Namespace()
for _n, _c in _classes.items():
    setattr(P, _n, _c)
    globals()[_n] = _c
for _n, _v in TOKENS.items():
    setattr(P, _n, _v)


def node_class(name: str):
    return _classes[name]


MAGIC = b"BBXIR1\n"


def dump(root, fh) -> None:
    """Write a compiled program."""
    old = sys.getrecursionlimit()
    sys.setrecursionlimit(max(old, 50000))
    try:
        fh.write(MAGIC)
        pickle.dump(root, fh, protocol=4)
    finally:
        sys.setrecursionlimit(old)


class _Unpickler(pickle.Unpickler):
    """Only IR classes may be rebuilt, so a compiled file cannot run arbitrary code."""

    def find_class(self, module, name):
        if module == __name__ and (name in _classes or name == "Tok"):
            return Tok if name == "Tok" else _classes[name]
        raise pickle.UnpicklingError(f"{module}.{name} is not allowed in a compiled program")


def load(fh):
    """Read a compiled program written by dump. Raises ValueError if it is not one."""
    if fh.read(len(MAGIC)) != MAGIC:
        raise ValueError("not a compiled BBx program")
    old = sys.getrecursionlimit()
    sys.setrecursionlimit(max(old, 50000))
    try:
        return _Unpickler(fh).load()
    except (pickle.UnpicklingError, EOFError, AttributeError, IndexError, KeyError) as exc:
        raise ValueError(f"damaged compiled program: {exc}") from exc
    finally:
        sys.setrecursionlimit(old)
