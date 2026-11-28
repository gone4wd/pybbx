"""Program structure: flattened statements, call frames and user functions."""

from typing import Any, List, Optional


class Stmt:
    """One flattened statement plus the links filled in by _link_blocks."""

    def __init__(self, ctx, line: int):
        self.ctx = ctx
        self.line = line
        self.else_idx: Optional[int] = None
        self.end_idx: Optional[int] = None
        self.start_idx: Optional[int] = None
        self.cases: List[int] = []


class Frame:
    def __init__(self, is_func: bool = False, local_vars: Optional[dict] = None):
        self.is_func = is_func
        self.locals = local_vars
        self.gosub: List[int] = []
        self.returned = False
        self.retval: Any = None


class Func:
    def __init__(self, name: str, params: List[str], expr=None, body_start: Optional[int] = None):
        self.name = name
        self.params = params
        self.expr = expr
        self.body_start = body_start
