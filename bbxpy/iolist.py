"""Input and output item lists: array[ALL], * (null field), IOLIST / IOL=, verify options.

READ / INPUT / DREAD lists are flattened to entries:
    ("var",  name, setter, verify_ctx)   a variable that receives the next field
    ("skip",)                            `*`: the field is read but not assigned
    ("out",  kind, ctx)                  text, a mnemonic or @(): output during input
(READ page, Inputlist Items; IOLIST page.)
"""

import itertools
from decimal import Decimal, InvalidOperation
from typing import Any, Callable, List

from .errors import BBxError, BranchTaken
from .values import fmt_num, unquote

from bbxgen.BBxParser import BBxParser

P = BBxParser


class IoListMixin:
    # -- IOLIST statement and IOL= lookup ------------------------------------------------
    def visitIolistStmt(self, ctx):
        pass  # skipped during normal execution (IOLIST page)

    def _iolist_items(self, target_ctx, depth: int = 0):
        """The PrintItem contexts of the IOLIST that `target` names."""
        if depth > 50:
            raise BBxError(45, "IOLIST nesting too deep")
        idx = self._resolve(target_ctx)
        stmt = self.stmts[idx].ctx
        if not isinstance(stmt, P.IolistStmtContext):
            raise BBxError(20, "no IOLIST at that line")
        plist = stmt.printList()
        return list(plist.printItem()) if plist is not None else []

    # -- arrays ----------------------------------------------------------------------------
    def _all_indexes(self, name: str):
        arr = self.arrays.get(name)
        if arr is None:
            raise BBxError(42, name)
        ranges = [range(lo, hi + 1) for lo, hi in arr.bounds]
        return arr, itertools.product(*ranges)  # row major

    def _all_values(self, name: str) -> list:
        arr, indexes = self._all_indexes(name)
        return [arr.get(i) for i in indexes]

    # -- output items ------------------------------------------------------------------------
    def _field_values(self, plist) -> list:
        """The data fields of an output list, for storing a record: mnemonics and @() are not data."""
        values: list = []
        if plist is None:
            return values
        for item in plist.printItem():
            self._collect_fields(item, values, 0)
        return values

    def _collect_fields(self, item, values: list, depth: int):
        if item.mnemonic() is not None or item.atPos() is not None:
            return
        if item.ALL() is not None:
            values.extend(self._all_values(item.IDENT().getText().upper()))
        elif item.STAR() is not None:
            values.append("")
        elif item.IOL() is not None:
            for sub in self._iolist_items(item.target(), depth):
                self._collect_fields(sub, values, depth + 1)
        else:
            values.append(self._item_value(item))

    # -- input items ---------------------------------------------------------------------------
    def _make_entries(self, ilist) -> List[tuple]:
        entries: List[tuple] = []
        if ilist is None:
            return entries
        for item in ilist.inputItem():
            self._entries_for(item, entries)
        return entries

    def _entries_for(self, item, entries: list):
        if isinstance(item, P.InVarContext):
            lv = item.lvalue()
            name = self._lvalue_name(lv)
            entries.append(("var", name, lambda v, lv=lv: self._assign(lv, v), item))
        elif isinstance(item, P.InAllContext):
            name = item.IDENT().getText().upper()
            arr, indexes = self._all_indexes(name)
            for idx in indexes:
                entries.append(("var", name, lambda v, a=arr, i=idx, n=name: self._store_elem(n, a, i, v), None))
        elif isinstance(item, P.InSkipContext):
            entries.append(("skip",))
        elif isinstance(item, P.InIolContext):
            for sub in self._iolist_items(item.target()):
                self._iol_entry(sub, entries, 0)
        elif isinstance(item, P.InMnemonicContext):
            entries.append(("out", "mnemonic", item.mnemonic()))
        elif isinstance(item, P.InAtContext):
            entries.append(("out", "at", item.atPos()))
        elif isinstance(item, P.InTextContext):
            entries.append(("out", "text", item.STRING()))

    def _iol_entry(self, sub, entries: list, depth: int):
        """An IOLIST used for input: simple variables and array[ALL] are input, the rest is output."""
        if depth > 50:
            raise BBxError(45, "IOLIST nesting too deep")
        if sub.ALL() is not None:
            name = sub.IDENT().getText().upper()
            arr, indexes = self._all_indexes(name)
            for idx in indexes:
                entries.append(("var", name, lambda v, a=arr, i=idx, n=name: self._store_elem(n, a, i, v), None))
        elif sub.STAR() is not None:
            entries.append(("skip",))
        elif sub.IOL() is not None:
            for deeper in self._iolist_items(sub.target(), depth):
                self._iol_entry(deeper, entries, depth + 1)
        elif sub.mnemonic() is not None:
            entries.append(("out", "mnemonic", sub.mnemonic()))
        elif sub.atPos() is not None:
            entries.append(("out", "at", sub.atPos()))
        else:
            expr = sub.expr(0)
            prim = expr.primary() if isinstance(expr, P.PrimaryExprContext) else None
            if isinstance(prim, P.VariableContext):
                name = prim.IDENT().getText().upper()
                entries.append(("var", name, lambda v, n=name: self._set_var(n, v), None))
            elif isinstance(prim, P.ArrayElemContext):
                name = prim.IDENT().getText().upper()
                idx_ctx = prim.exprList().expr()
                entries.append(("var", name, lambda v, n=name, c=idx_ctx: self._store_elem(
                    n, self.arrays.get(n), tuple(self._int(self.visit(e)) for e in c), v), None))
            else:
                entries.append(("out", "value", sub))

    def _store_elem(self, name: str, arr, idx: tuple, value):
        if arr is None:
            raise BBxError(42, name)
        if arr.is_string != self._is_str(name):
            raise BBxError(26, name)
        value = self._coerce(name, value)
        arr.set(idx, value)

    # -- running entries -----------------------------------------------------------------------
    def _feed(self, entries: List[tuple], next_field: Callable[[], Any], write=None, get_col=None):
        """Walk the entries: read a field for each variable, output the rest when `write` is given."""
        for entry in entries:
            kind = entry[0]
            if kind == "var":
                _, name, setter, verify = entry
                raw = next_field()
                setter(self._verified(name, raw, verify))
            elif kind == "skip":
                next_field()
            elif write is not None:
                _, what, ctx = entry
                if what == "mnemonic":
                    write(self._mnemonic_text(ctx))
                elif what == "at":
                    write(self._at_text(ctx, get_col() if get_col else 0))
                elif what == "text":
                    write(unquote(ctx.getText()))
                else:
                    self._print_one(ctx, write, get_col or (lambda: 0), False)

    def _verified(self, name: str, raw, verify):
        """Convert one field for `name`, applying verify options first (READ page)."""
        is_text = isinstance(raw, str)
        opts = verify.verifyItem() if verify is not None and verify.verifyItem() else []
        for v in opts:
            if isinstance(v, P.VerifyMatchContext):
                lit = v.STRING() or v.HEXSTRING()
                text = unquote(lit.getText()) if v.STRING() is not None else self._hex_text(lit.getText())
                if is_text and raw == text:
                    self._jump(self._resolve(v.target()))
                    raise BranchTaken()
        if self._is_str(name):
            if not is_text:
                raw = fmt_num(raw)
            for v in opts:
                if isinstance(v, P.VerifyLenContext):
                    if v.IDENT().getText().upper() != "LEN":
                        raise BBxError(45, "unknown verify option")
                    lo = self._int(self.visit(v.expr(0)))
                    hi = self._int(self.visit(v.expr(1)))
                    if not lo <= len(raw) <= hi:
                        raise BBxError(45, f"input length must be {lo} to {hi}")
            return raw
        # numeric variable
        if is_text:
            try:
                value = Decimal(raw.strip())
            except InvalidOperation:
                raise BBxError(26, f"not a number: {raw!r}")
        else:
            value = raw
        for v in opts:
            if isinstance(v, P.VerifyRangeContext):
                limit = self._num(self.visit(v.expr()))
                places = max(0, -limit.as_tuple().exponent)
                lo, hi = (Decimal(0), limit) if limit >= 0 else (limit, -limit)
                if not lo <= value <= hi or max(0, -value.as_tuple().exponent) > places:
                    raise BBxError(45, f"{value} is outside the allowed range")
        return value

    @staticmethod
    def _hex_text(token: str) -> str:
        digits = token.strip("$")
        return "".join(chr(int(digits[i:i + 2], 16)) for i in range(0, len(digits), 2))
