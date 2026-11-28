"""Expression evaluation (visit methods that return values)."""

import datetime
from decimal import Decimal, InvalidOperation
from .errors import BBxError, BranchTaken
from .values import ZERO, ONE, unquote
from .program import Frame, Func
from .masks import format_mask, format_string_mask

from bbxgen.BBxParser import BBxParser

P = BBxParser  # short alias for parse-tree context classes


class ExpressionMixin:
    """Expression evaluation (visit methods that return values)."""

    def visitPrimaryExpr(self, ctx):
        return self.visit(ctx.primary())

    def visitParens(self, ctx):
        return self.visit(ctx.expr())

    def visitNumberLit(self, ctx):
        return Decimal(ctx.NUMBER().getText())

    def visitStringLit(self, ctx):
        return unquote(ctx.STRING().getText())

    def visitVariable(self, ctx):
        name = ctx.IDENT().getText().upper()
        if name == "ERR":
            return Decimal(self.err_code)
        if name == "ARGC":
            return Decimal(len(self.argv))
        if name == "TIM":
            now = datetime.datetime.now()
            return self._q(Decimal(str(now.hour + now.minute / 60 + now.second / 3600)))
        if name == "DAY":
            return datetime.datetime.now().strftime("%m/%d/%y")
        if name in self.arrays:
            raise BBxError(45, f"{name} is an array; use {name}[...]")
        return self._get_var(name)

    def visitArrayElem(self, ctx):
        name = ctx.IDENT().getText().upper()
        arr = self.arrays.get(name)
        if arr is None:
            raise BBxError(42, name)
        idx = tuple(self._int(self.visit(e)) for e in ctx.exprList().expr())
        return arr.get(idx)

    def visitHexLit(self, ctx):
        digits = ctx.HEXSTRING().getText()[1:-1]
        if len(digits) % 2:
            raise BBxError(45, "a hex string needs an even number of digits")
        return bytes.fromhex(digits).decode("latin-1")

    def visitPowExpr(self, ctx):
        a = self._num(self.visit(ctx.expr(0)))
        b = self._num(self.visit(ctx.expr(1)))
        try:
            return self._q(self.ctx.power(a, b))
        except InvalidOperation:
            raise BBxError(45, "invalid exponentiation")

    def visitUnaryExpr(self, ctx):
        v = self._num(self.visit(ctx.expr()))
        if ctx.op.type == P.BANG:
            return ONE if v == 0 else ZERO
        return -v if ctx.op.type == P.MINUS else v

    def visitMulExpr(self, ctx):
        a = self._num(self.visit(ctx.expr(0)))
        b = self._num(self.visit(ctx.expr(1)))
        if ctx.op.type == P.STAR:
            return self._q(self.ctx.multiply(a, b))
        if b == 0:
            raise BBxError(40)
        return self._q(self.ctx.divide(a, b))

    def visitAddExpr(self, ctx):
        a = self.visit(ctx.expr(0))
        b = self.visit(ctx.expr(1))
        if isinstance(a, str) and isinstance(b, str):
            if ctx.op.type == P.MINUS:
                raise BBxError(26, "cannot subtract strings")
            return a + b
        a, b = self._num(a), self._num(b)
        r = self.ctx.add(a, b) if ctx.op.type == P.PLUS else self.ctx.subtract(a, b)
        return self._q(r)

    def visitCmpExpr(self, ctx):
        a = self.visit(ctx.expr(0))
        b = self.visit(ctx.expr(1))
        if type(a) is not type(b):
            raise BBxError(26, "cannot compare a string with a number")
        t = ctx.op.type
        res = {
            P.EQ: a == b, P.NE: a != b, P.LT: a < b,
            P.LE: a <= b, P.GT: a > b, P.GE: a >= b,
        }[t]
        return ONE if res else ZERO

    def visitLogicExpr(self, ctx):
        """AND / OR are logical (Numeric and Logical Operators page): the result is 1 or 0, any
        nonzero operand is true, and the second operand is skipped when the first decides it."""
        first = self._truth(self.visit(ctx.expr(0)))
        if ctx.op.type == P.AND:
            result = first and self._truth(self.visit(ctx.expr(1)))
        else:
            result = first or self._truth(self.visit(ctx.expr(1)))
        return ONE if result else ZERO

    def visitMaskCall(self, ctx):
        name = ctx.IDENT().getText().upper()
        exprs = ctx.expr()
        if name == "DATE":
            args = [self.visit(e) for e in exprs[:-1]]
            return self.fn_date(args, self._str(self.visit(exprs[-1])))
        if name != "STR" or len(exprs) != 2:
            raise BBxError(21, "only STR(n:mask) and DATE(n:format) accept a colon")
        value = self.visit(exprs[0])
        mask = self._str(self.visit(exprs[1]))
        if isinstance(value, str):
            return format_string_mask(value, mask)
        return format_mask(value, mask)

    def visitCallOrSubstr(self, ctx):
        name = ctx.getChild(0).getText().upper()
        args_ctx = list(ctx.exprList().expr()) if ctx.exprList() is not None else []

        # Function-level options: trailing ERR=label / END=label (and IND=, KNUM= for the key
        # functions). END= takes end-of-file (error 2) ahead of ERR= (Error Trapping Rules).
        opts = {}
        if ctx.fnEnd() is not None:
            opts["END"] = ctx.fnEnd().expr().getText()
        if name in self.builtins:
            while len(args_ctx) > 1:
                text = args_ctx[-1].getText()
                key = text.split("=", 1)[0].upper()
                if "=" not in text or key not in ("ERR", "END", "IND", "KNUM"):
                    break
                opts[key] = text.split("=", 1)[1]
                args_ctx.pop()
        if opts:
            try:
                return self._call_builtin(name, args_ctx)
            except BBxError as exc:
                label = opts.get("END") if exc.code == 2 else None
                label = label or opts.get("ERR")
                if label is None:
                    raise
                self._branch_on_error(exc.code, self._resolve_label_text(label))
                raise BranchTaken()

        if not self._is_str(name) and name in self.arrays:  # A(1) for A[1] (accepted for porting)
            return self.arrays[name].get(tuple(self._int(self.visit(e)) for e in args_ctx))

        if self._is_str(name):  # substring read: A$(start[,len])
            if name in self.arrays:
                raise BBxError(45, f"{name} is an array; use {name}[...]")
            if not 1 <= len(args_ctx) <= 2:
                raise BBxError(45, "substring takes (start[,length])")
            s = self._get_var(name)
            start = self._int(self.visit(args_ctx[0]))
            length = self._int(self.visit(args_ctx[1])) if len(args_ctx) == 2 else None
            return s[self._substring_range(start, length, len(s))]

        return self._call_builtin(name, args_ctx)

    @staticmethod
    def _substring_range(start: int, length, n: int) -> slice:
        """Substring rules (Substrings page): start 0 or negative and length < 0 are error 47;
        a zero length yields "" for any start up to N+1; otherwise the whole range must lie
        inside the string."""
        if length is not None and length < 0:
            raise BBxError(47, "negative substring length")
        if length == 0:
            if not 0 <= start <= n + 1:
                raise BBxError(47, "substring start out of range")
            return slice(0, 0)
        if start < 1 or start > n + 1 and length is None or start > n:
            raise BBxError(47, "substring start out of range")
        if length is None:
            return slice(start - 1, None)
        if start - 1 + length > n:
            raise BBxError(47, "substring extends past end of string")
        return slice(start - 1, start - 1 + length)

    def _call_builtin(self, name, args_ctx):
        entry = self.builtins.get(name)
        if entry is None:
            raise BBxError(21, name)
        func, lo, hi = entry
        if not lo <= len(args_ctx) <= hi:
            raise BBxError(45, f"{name} takes {lo}..{hi} arguments")
        if name == "POS":
            return self._pos(args_ctx)
        return func([self.visit(a) for a in args_ctx])

    def visitUserFnCall(self, ctx):
        name = ctx.FNNAME().getText().upper()
        func = self.functions.get(name)
        if func is None:
            raise BBxError(44, name)
        args = [self.visit(e) for e in ctx.exprList().expr()] if ctx.exprList() else []
        return self._call_function(func, args)

    def _call_function(self, func: Func, args: list):
        if len(args) != len(func.params):
            raise BBxError(45, f"{func.name} expects {len(func.params)} argument(s)")
        local = {p: self._coerce(p, a) for p, a in zip(func.params, args)}
        frame = Frame(is_func=True, local_vars=local)
        if len(self.frames) > 200:
            raise BBxError(45, "function call nesting too deep")
        self.frames.append(frame)
        saved = (self.pc, self.next_pc, self.jumped)
        try:
            if func.expr is not None:
                result = self.visit(func.expr)
            else:
                self._run(func.body_start, frame, top=False)
                result = frame.retval
                if result is None:
                    result = self._default(func.name)
        finally:
            self.frames.pop()
            self.pc, self.next_pc, self.jumped = saved
        return self._coerce(func.name, result)
