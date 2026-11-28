"""Expression evaluation (visit methods that return values)."""

import datetime
from decimal import Decimal, InvalidOperation
from .errors import BBxError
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
        a = self._int(self.visit(ctx.expr(0)))
        b = self._int(self.visit(ctx.expr(1)))
        return Decimal(a & b) if ctx.op.type == P.AND else Decimal(a | b)

    def visitMaskCall(self, ctx):
        if ctx.IDENT().getText().upper() != "STR":
            raise BBxError(21, "only STR(n:mask) accepts a mask")
        value = self.visit(ctx.expr(0))
        mask = self._str(self.visit(ctx.expr(1)))
        if isinstance(value, str):
            return format_string_mask(value, mask)
        return format_mask(value, mask)

    def visitCallOrSubstr(self, ctx):
        name = ctx.IDENT().getText().upper()
        args_ctx = ctx.exprList().expr() if ctx.exprList() is not None else []

        if not self._is_str(name) and name in self.arrays:  # A(1) for A[1] (accepted for porting)
            return self.arrays[name].get(tuple(self._int(self.visit(e)) for e in args_ctx))

        if self._is_str(name):  # substring read: A$(start[,len])
            if name in self.arrays:
                raise BBxError(45, f"{name} is an array; use {name}[...]")
            if not 1 <= len(args_ctx) <= 2:
                raise BBxError(45, "substring takes (start[,length])")
            s = self._get_var(name)
            start = self._int(self.visit(args_ctx[0]))
            if start < 1:
                raise BBxError(41, "substring start must be >= 1")
            if len(args_ctx) == 2:
                length = self._int(self.visit(args_ctx[1]))
                if length < 0:
                    raise BBxError(41, "negative substring length")
                return s[start - 1: start - 1 + length]
            return s[start - 1:]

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
