"""Built-in functions; arguments arrive already evaluated."""

import math
import re
from decimal import Decimal, InvalidOperation, ROUND_DOWN, ROUND_HALF_UP
from .errors import ERROR_MESSAGES, BBxError
from .values import ZERO, ONE, TabMarker, fmt_num

from bbxgen.BBxParser import BBxParser

P = BBxParser  # short alias for parse-tree context classes


class BuiltinsMixin:
    """Built-in functions; arguments arrive already evaluated."""

    def fn_len(self, a): return Decimal(len(self._str(a[0])))

    def fn_str(self, a): return fmt_num(self._num(a[0]))

    def fn_val(self, a):
        text = self._str(a[0]).strip()
        if text == "":
            return ZERO
        try:
            return Decimal(text)
        except InvalidOperation:
            raise BBxError(26, f"VAL of {text!r}")

    def fn_chr(self, a):
        n = self._int(a[0])
        if not 0 <= n <= 0x10FFFF:
            raise BBxError(45, "CHR code out of range")
        return chr(n)

    def fn_asc(self, a):
        s = self._str(a[0])
        if not s:
            raise BBxError(45, "ASC of empty string")
        return Decimal(ord(s[0]))

    def fn_trim(self, a): return self._str(a[0]).strip()

    def fn_ucs(self, a): return self._str(a[0]).upper()

    # Bitwise functions on strings (AND/IOR/XOR/NOT pages): bit by bit over equal-length strings.
    def _bitwise(self, a, op):
        x, y = self._str(a[0]), self._str(a[1])
        if len(x) != len(y):
            raise BBxError(45, "bitwise function arguments must be the same length")
        return "".join(chr(op(ord(p), ord(q)) & 0xFF) for p, q in zip(x, y))

    def fn_and(self, a): return self._bitwise(a, lambda p, q: p & q)

    def fn_ior(self, a): return self._bitwise(a, lambda p, q: p | q)

    def fn_xor(self, a): return self._bitwise(a, lambda p, q: p ^ q)

    def fn_not(self, a):
        return "".join(chr(~ord(c) & 0xFF) for c in self._str(a[0]))

    # Key functions (KEY/KEYF/KEYL/KEYN/KEYP page). The file pointer sits on the next record to
    # be read: after READ of key k, KEYP() is k and KEY() is the key after k.
    def _keyed(self, a):
        c = self._channel(self._int(a[0]))
        if c.kind != "keyed":
            raise BBxError(17, "not a keyed file")
        return c

    @staticmethod
    def _need(key):
        if key is None:
            raise BBxError(2, "end of file")
        return key

    def _pointer(self, c):
        """Key of the record at the file pointer, or None at end of file."""
        return c.records.next_key(c.last_key)

    def fn_key(self, a):
        c = self._keyed(a)
        return self._need(self._pointer(c))

    def fn_keyf(self, a):
        return self._need(self._keyed(a).records.first_key())

    def fn_keyl(self, a):
        return self._need(self._keyed(a).records.final_key())

    def fn_keyn(self, a):
        c = self._keyed(a)
        cur = self._need(self._pointer(c))
        return self._need(c.records.next_key(cur))

    def fn_keyp(self, a):
        c = self._keyed(a)
        cur = self._pointer(c)
        if cur is None:
            return self._need(c.records.final_key())
        return self._need(c.records.prev_key(cur))

    def fn_lcs(self, a): return self._str(a[0]).lower()

    def fn_pad(self, a):
        """PAD(str,len{,padtype{,padchr}}): padtype "L", "C" or "R" (BASIS PAD page).

        Not stated by the docs, so inferred: default type L, default pad character
        a space, a third argument that is not L/C/R is taken as the pad character
        (the page's PAD("A",6,"_") example), a string longer than len is truncated.
        """
        s, n = self._str(a[0]), self._int(a[1])
        ptype, fill = "L", " "
        if len(a) > 2:
            t = self._str(a[2])
            if t.upper() in ("L", "C", "R") and len(t) == 1:
                ptype = t.upper()
                if len(a) > 3:
                    fill = self._str(a[3])[:1] or " "
            else:
                fill = t[:1] or " "
        if n < 0:
            raise BBxError(45, "PAD length must be >= 0")
        s = s[:n]
        if ptype == "R":
            return s.rjust(n, fill)
        if ptype == "C":
            left = (n - len(s)) // 2
            return fill * left + s + fill * (n - len(s) - left)
        return s.ljust(n, fill)

    def fn_num(self, a):
        text = self._str(a[0]).strip(" ")
        if not re.fullmatch(r"[+-]?(\d+\.?\d*|\.\d+)", text):
            raise BBxError(26, f"NUM of {text!r}")
        return Decimal(text)

    def fn_sub(self, a):
        s, old, new = self._str(a[0]), self._str(a[1]), self._str(a[2])
        return s if old == "" else s.replace(old, new)

    def fn_hta(self, a): return "".join(f"{ord(c) & 0xFF:02X}" for c in self._str(a[0]))

    def fn_ath(self, a):
        try:
            return bytes.fromhex(self._str(a[0])).decode("latin-1")
        except ValueError:
            raise BBxError(45, "ATH needs an even-length hex string")

    def fn_bin(self, a):
        n, size = self._int(a[0]), self._int(a[1])
        if size < 1:
            raise BBxError(45, "BIN length must be >= 1")
        try:
            return n.to_bytes(size, "big", signed=True).decode("latin-1")
        except OverflowError:
            raise BBxError(45, "BIN value does not fit")

    def fn_dec(self, a):
        s = self._str(a[0])
        if not s:
            raise BBxError(45, "DEC of empty string")
        return Decimal(int.from_bytes(s.encode("latin-1", "replace"), "big", signed=True))

    def fn_int(self, a): return self._num(a[0]).to_integral_value(rounding=ROUND_DOWN)

    def fn_fpt(self, a):
        x = self._num(a[0])
        return x - x.to_integral_value(rounding=ROUND_DOWN)

    def fn_abs(self, a): return abs(self._num(a[0]))

    def fn_sgn(self, a):
        x = self._num(a[0])
        return ONE if x > 0 else (Decimal(-1) if x < 0 else ZERO)

    def fn_sqr(self, a):
        try:
            return self._q(self.ctx.sqrt(self._num(a[0])))
        except InvalidOperation:
            raise BBxError(45, "SQR of a negative number")

    def fn_trig(self, f):
        def inner(a):
            try:
                return self._q(Decimal(repr(f(float(self._num(a[0]))))))
            except (OverflowError, ValueError):
                raise BBxError(45, "math range error")
        return inner

    def fn_log(self, a):
        x = self._num(a[0])
        if x <= 0:
            raise BBxError(45, "LOG of a non-positive number")
        return self._q(Decimal(repr(math.log(float(x)))))

    def fn_rnd(self, a):
        n = self._num(a[0])
        if n > 0:
            return Decimal(self.rng.randrange(int(n)))
        if n < 0:
            if n < -32767:
                raise BBxError(45, "RND seed must be -32767..32767")
            self.rng.seed(int(-n))
        return self._q(Decimal(repr(self.rng.random())))

    def fn_round(self, a):
        x, p = self._num(a[0]), self._int(a[1])
        return x.quantize(Decimal(1).scaleb(-p), rounding=ROUND_HALF_UP, context=self.ctx)

    def fn_min(self, a): return min(self._num(x) for x in a)

    def fn_max(self, a): return max(self._num(x) for x in a)

    def fn_mod(self, a):
        x, y = self._num(a[0]), self._num(a[1])
        if y == 0:
            raise BBxError(40)
        return self.ctx.remainder(x, y)

    def fn_tab(self, a): return TabMarker(self._int(a[0]))

    def fn_errmes(self, a):
        return ERROR_MESSAGES.get(self._int(a[0]), "Unknown error")

    def _pos(self, args_ctx):
        first = args_ctx[0]
        # POS(needle=haystack[,step[,occurrence]]): the '=' is part of the syntax
        if not (isinstance(first, P.CmpExprContext) and first.op.type == P.EQ):
            raise BBxError(45, "POS syntax is POS(find$=in$)")
        needle = self._str(self.visit(first.expr(0)))
        hay = self._str(self.visit(first.expr(1)))
        step = self._int(self.visit(args_ctx[1])) if len(args_ctx) > 1 else 1
        occ = self._int(self.visit(args_ctx[2])) if len(args_ctx) > 2 else 1
        if step < 1 or occ < 1:
            raise BBxError(45, "POS step and occurrence must be >= 1")
        if needle == "":
            return ZERO
        count = 0
        for i in range(0, len(hay), step):
            if hay.startswith(needle, i):
                count += 1
                if count == occ:
                    return Decimal(i + 1)
        return ZERO
