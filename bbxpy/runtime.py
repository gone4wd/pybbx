"""Program execution, variables, type coercion and PRECISION."""

from typing import Optional
from decimal import Context, Decimal, InvalidOperation, ROUND_DOWN, ROUND_HALF_UP
from .errors import BranchTaken, BBxError, BBxRuntimeError
from .values import ZERO
from .program import Frame

from bbxgen.BBxParser import BBxParser

P = BBxParser  # short alias for parse-tree context classes


class RuntimeMixin:
    """Program execution, variables, type coercion and PRECISION."""

    def _set_precision(self, n: int):
        if n == -1:
            # floating point mode (approximated with 16 significant digits)
            self.prec = -1
            self.qexp = None
            self.ctx = Context(prec=16, rounding=ROUND_HALF_UP)
            return
        if n < 0 or n > 255:
            raise BBxError(45, "PRECISION must be 0..255 or -1")
        self.prec = n
        self.qexp = Decimal(1).scaleb(-n)
        self.ctx = Context(prec=n + 80, rounding=ROUND_HALF_UP)

    def _q(self, d: Decimal) -> Decimal:
        if self.qexp is None:
            return d
        return d.quantize(self.qexp, rounding=ROUND_HALF_UP, context=self.ctx)

    def run(self):
        self.running = True
        self.frames = [Frame()]
        try:
            self._run(0, self.frames[0], top=True)
        finally:
            self.running = False
            self._close_all()

    def _run(self, start: int, frame: Frame, top: bool):
        pc = start
        n = len(self.stmts)
        while self.running and pc < n and not frame.returned:
            stmt = self.stmts[pc]
            self.pc = pc
            self.next_pc = pc + 1
            self.jumped = False
            try:
                self.visit(stmt.ctx)
            except BranchTaken:
                if not top:
                    raise
                pc = self.next_pc
                continue
            except (InvalidOperation, OverflowError, ValueError) as exc:
                converted = BBxError(45, str(exc))
                if not top:
                    raise converted from exc
                self._on_error(converted, pc, top)
                pc = self.next_pc
                continue
            except BBxError as exc:
                if not top:
                    raise
                self._on_error(exc, pc, top)
                pc = self.next_pc
                continue
            pc = self.next_pc

    def _on_error(self, exc: BBxError, pc: int, top: bool):
        if not top or self.err_target is None:
            raise BBxRuntimeError(exc.code, exc.message, self.stmts[pc].line) from exc
        # SETERR branch: the current SETERR is saved for RETRY and reset to zero
        saved, self.err_target = self.err_target, None
        self._branch_on_error(exc.code, saved, pc, saved)

    def _branch_on_error(self, code: int, target_idx: int, pc: Optional[int] = None, saved=False):
        """Take an error branch: ERR is set and the statement is saved for RETRY along with
        the SETERR value to restore. A branch to the line that held the error leaves the saved
        RETRY information alone (Error Trapping Rules)."""
        pc = self.pc if pc is None else pc
        self.err_code = code
        if self.stmts[target_idx].line != self.stmts[pc].line:
            self.err_pc = pc
            self.seterr_saved = self.err_target if saved is False else saved
        self._jump(target_idx)

    def _jump(self, idx: int):
        self.next_pc = idx
        self.jumped = True

    def _resolve(self, target) -> int:
        """target rule: IDENT label or NUMBER line number."""
        if target.NUMBER() is not None:
            num = int(Decimal(target.NUMBER().getText()))
            if num not in self.lines:
                raise BBxError(20, f"line {num}")
            return self.lines[num]
        name = target.IDENT().getText().upper()
        if name not in self.labels:
            raise BBxError(20, name)
        return self.labels[name]

    def _resolve_label_text(self, text: str) -> int:
        text = text.strip().upper()
        if text.isdigit() and int(text) in self.lines:
            return self.lines[int(text)]
        if text in self.labels:
            return self.labels[text]
        raise BBxError(20, text)

    @staticmethod
    def _is_str(name: str) -> bool:
        return name.endswith("$")

    def _default(self, name: str):
        return "" if self._is_str(name) else ZERO

    def _coerce(self, name: str, value):
        if self._is_str(name):
            if not isinstance(value, str):
                raise BBxError(26, f"{name} needs a string")
            n = self.strlen.get(name)
            if n is not None:
                value = value[:n].ljust(n)
            return value
        if not isinstance(value, Decimal):
            raise BBxError(26, f"{name} needs a number")
        if name.endswith("%"):
            value = self._integer_value(value)
        return value

    @staticmethod
    def _integer_value(value: Decimal) -> Decimal:
        """Integer variables (Integer Variables and Arrays page): storing a non-integer is an
        error. The page gives no number, so 41 is used; values are 32-bit."""
        if value != value.to_integral_value():
            raise BBxError(41, f"{value} is not an integer")
        if not -2**31 <= value < 2**31:
            raise BBxError(41, f"{value} does not fit in 32 bits")
        return value

    def _get_var(self, name: str):
        frame = self.frames[-1]
        if frame.locals is not None and name in frame.locals:
            return frame.locals[name]
        return self.globals.get(name, self._default(name))

    def _set_var(self, name: str, value):
        value = self._coerce(name, value)
        frame = self.frames[-1]
        if frame.locals is not None and name in frame.locals:
            frame.locals[name] = value
        else:
            self.globals[name] = value

    def _num(self, v) -> Decimal:
        if not isinstance(v, Decimal):
            raise BBxError(26, "number expected")
        return v

    def _str(self, v) -> str:
        if not isinstance(v, str):
            raise BBxError(26, "string expected")
        return v

    def _int(self, v) -> int:
        return int(self._num(v).to_integral_value(rounding=ROUND_DOWN))

    def _truth(self, v) -> bool:
        return self._num(v) != 0

    def _assign(self, lv, value):
        if isinstance(lv, P.VarLvalueContext):
            self._set_var(lv.IDENT().getText().upper(), value)
        elif isinstance(lv, P.ArrayLvalueContext):
            name = lv.IDENT().getText().upper()
            arr = self.arrays.get(name)
            if arr is None:
                raise BBxError(42, name)
            idx = tuple(self._int(self.visit(e)) for e in lv.exprList().expr())
            # type check using the array's own element type
            if arr.is_string and not isinstance(value, str):
                raise BBxError(26, f"{name} needs a string")
            if not arr.is_string and not isinstance(value, Decimal):
                raise BBxError(26, f"{name} needs a number")
            if name.endswith("%"):
                value = self._integer_value(value)
            arr.set(idx, value)
        elif isinstance(lv, P.FieldLvalueContext):
            self._set_field(lv.FIELDREF().getText(), value)
        else:  # substring assignment A$(start[,len]) = value, or numeric A(i) = value
            name = lv.IDENT().getText().upper()
            if not self._is_str(name) and name in self.arrays:
                if not isinstance(value, Decimal):
                    raise BBxError(26, f"{name} needs a number")
                self.arrays[name].set(tuple(self._int(self.visit(e)) for e in lv.expr()), value)
                return
            if not self._is_str(name):
                raise BBxError(26, "substring needs a string variable")
            value = self._str(value)
            exprs = lv.expr()
            start = self._int(self.visit(exprs[0]))
            if start < 1:
                raise BBxError(47, "substring start must be >= 1")
            length = self._int(self.visit(exprs[1])) if len(exprs) > 1 else len(value)
            cur = self._get_var(name)
            if start - 1 > len(cur):
                cur = cur.ljust(start - 1)
            piece = value.ljust(length)[:length]
            self._set_var(name, cur[: start - 1] + piece + cur[start - 1 + length:])
