"""Built-in functions; arguments arrive already evaluated."""

import datetime
import math
import re
import sys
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

    def fn_fill(self, a):
        """FILL(int{,string}): the string repeated to int bytes, spaces when omitted (FILL page).
        A negative length and an empty string are errors here (45); the page is silent."""
        n = self._int(a[0])
        pat = self._str(a[1]) if len(a) > 1 else " "
        if n < 0 or pat == "":
            raise BBxError(45, "FILL needs a length >= 0 and a non-empty string")
        return (pat * (n // len(pat) + 1))[:n]

    def fn_swap(self, a):
        """SWAP(str1{,str2}): bit 1 of str2's low three bits swaps adjacent bytes, bit 2 adjacent
        words, bit 4 adjacent long words (SWAP page table). Omitted: the host's order, taken here
        as a full 8-byte reverse on little-endian machines (option 7) and no change otherwise.
        Bytes beyond the last whole block are left unchanged."""
        data = self._str(a[0])
        if len(a) > 1:
            sel = self._str(a[1])
            if len(sel) != 1:
                raise BBxError(45, "SWAP option must be one byte")
            opt = ord(sel) & 7
        else:
            opt = 7 if sys.byteorder == "little" else 0
        block = 8 if opt & 4 else 4 if opt & 2 else 2 if opt & 1 else 1
        out = list(data)
        for base in range(0, len(data) - block + 1, block):
            cur = list(range(block))
            for bit, unit in ((4, 4), (2, 2), (1, 1)):
                if opt & bit:
                    groups = [cur[i:i + unit] for i in range(0, block, unit)]
                    for i in range(0, len(groups) - 1, 2):
                        groups[i], groups[i + 1] = groups[i + 1], groups[i]
                    cur = [x for g in groups for x in g]
            out[base:base + block] = [data[base + i] for i in cur]
        return "".join(out)

    def fn_pck(self, a):
        """PCK(num,size): size 1..6 bytes of packed decimal. A positive number uses all 2*size
        digits (the page packs 12345678 into 4 bytes); a negative one has a leading F nibble and
        2*size-1 digits, so -2 compares above -1 and negatives above positives, as the page says.
        The page does not give the byte layout; this one is mine (EXTENSIONS.md)."""
        size = self._int(a[1])
        if not 1 <= size <= 6:
            raise BBxError(45, "PCK size must be 1..6")
        n = self._int(a[0])
        room = 2 * size - (1 if n < 0 else 0)
        digits = f"{abs(n):d}".rjust(room, "0")[-room:]
        nibbles = ("F" if n < 0 else "") + digits
        return bytes.fromhex(nibbles).decode("latin-1")

    def fn_upk(self, a):
        raw = self._str(a[0])
        try:
            nibbles = raw.encode("latin-1").hex().upper()
        except UnicodeEncodeError:
            raise BBxError(45, "UPK needs a string made by PCK")
        negative = nibbles[:1] == "F"
        body = nibbles[1:] if negative else nibbles
        if not raw or len(raw) > 6 or not body.isdigit():
            raise BBxError(45, "UPK needs a string made by PCK")
        return Decimal(-int(body) if negative else int(body))

    def fn_ssort(self, a):
        """SSORT(str,recsize): the records in ascending byte order. The key form
        SSORT(str,size,keydesc,keylen) needs KGEN descriptors, which are not implemented."""
        if len(a) != 2:
            raise BBxError(45, "SSORT key descriptors are not supported")
        data, size = self._str(a[0]), self._int(a[1])
        if size < 1 or len(data) % size:
            raise BBxError(45, "SSORT record size must divide the string length")
        return "".join(sorted(data[i:i + size] for i in range(0, len(data), size)))

    def fn_crc(self, a):
        """CRC(a${,seed$}): 2-byte checksum; per byte XOR into the low byte, then eight right
        shifts with $A001$ (CRC page). The 2 bytes are taken as big-endian here."""
        seed = 0
        if len(a) > 1:
            sb = self._str(a[1])
            if len(sb) != 2:
                raise BBxError(45, "CRC seed must be 2 bytes")
            seed = (ord(sb[0]) << 8 | ord(sb[1])) & 0xFFFF
        for ch in self._str(a[0]):
            seed ^= ord(ch) & 0xFF
            for _ in range(8):
                seed = (seed >> 1) ^ 0xA001 if seed & 1 else seed >> 1
        return chr(seed >> 8) + chr(seed & 0xFF)

    def fn_cvs(self, a):
        """CVS(str,code): codes add up and run in ascending order (CVS page). Code 64 depends on
        OPTS/SETOPTS, which are not implemented, so it changes nothing."""
        text, code = self._str(a[0]), self._int(a[1])
        if not 0 <= code <= 127:
            raise BBxError(45, "CVS code must be 0..127")
        if code & 1:
            text = text.lstrip(" ")
        if code & 2:
            text = text.rstrip(" ")
        if code & 4:
            text = text.upper()
        if code & 8:
            text = text.lower()
        if code & 16:
            text = "".join(" " if ord(c) < 32 or ord(c) == 127 else c for c in text)
        if code & 32:
            text = re.sub(" {2,}", " ", text)
        return text

    # Julian day numbers (JUL page): day count from January 1, 4713 BC, changing at midnight.
    # The SQL JUL page anchors it: 1721426 is January 1, 1 AD. Python's proleptic Gregorian
    # ordinal gives the same count, so JDN = ordinal + 1721425 (1970-01-01 is 2440588).
    JDN_OFFSET = 1721425
    MONTHS = ("January", "February", "March", "April", "May", "June", "July", "August",
              "September", "October", "November", "December")
    DAYS = ("Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday")

    def fn_jul(self, a):
        """JUL(year,month,day): JUL(0,0,0) is today. A year below 100 is 19xx (00 is 1900)."""
        y, m, d = (self._int(x) for x in a)
        if (y, m, d) == (0, 0, 0):
            day = datetime.date.today()
        else:
            if 0 <= y < 100:
                y += 1900
            try:
                day = datetime.date(y, m, d)
            except ValueError:
                raise BBxError(41, f"JUL({y},{m},{d}) is not a date")
        return Decimal(day.toordinal() + self.JDN_OFFSET)

    def fn_date(self, a, fmt=None):
        """DATE(julian{,time}{:format}) (DATE page). Julian 0 is today, -1 is a null string; time
        is hours with a fraction and defaults to now. Indicators %Y %M %D %H %h %m %s %p take the
        modifiers z (zero-fill), s (short), l (long), p (packed CHR()) and d (decimal, default)."""
        n = self._int(a[0])
        if n == -1:
            return ""
        now = datetime.datetime.now()
        if n == 0:
            day = now.date()
        else:
            try:
                day = datetime.date.fromordinal(n - self.JDN_OFFSET)
            except (ValueError, OverflowError):
                raise BBxError(41, f"Julian day {n} is out of range")
        if len(a) > 1:
            hours = self._num(a[1])
            if not 0 <= hours < 24:
                raise BBxError(45, "DATE time must be 0 up to 24 hours")
            secs = int((hours * 3600).to_integral_value(rounding=ROUND_DOWN))
        else:
            secs = now.hour * 3600 + now.minute * 60 + now.second
        hh, mm, ss = secs // 3600, secs // 60 % 60, secs % 60
        h12 = hh % 12 or 12
        if fmt is None:
            fmt = "%Mz/%Dz/%Yz"

        def field(ind, mods):
            weekday = day.weekday()
            base = {"Y": day.year, "M": day.month, "D": day.day, "H": hh, "h": h12, "m": mm, "s": ss}
            if ind == "p":
                if mods:
                    raise BBxError(45, "%p takes no modifiers")
                return "PM" if hh >= 12 else "AM"
            if ind not in base:
                raise BBxError(45, f"unknown DATE indicator %{ind}")
            v = base[ind]
            if "p" in mods:
                return chr(v % 100 if ind == "Y" else v)
            if "s" in mods or "l" in mods:
                if ind == "M":
                    name = self.MONTHS[day.month - 1]
                    return name if "l" in mods else name[:3]
                if ind == "D":
                    name = self.DAYS[weekday]
                    return name if "l" in mods else name[:3]
                return str(v)
            if "z" in mods:
                return f"{v % 100:02d}" if ind == "Y" else f"{v:02d}"
            return str(v)

        out, i = [], 0
        while i < len(fmt):
            if fmt[i] != "%":
                out.append(fmt[i])
                i += 1
                continue
            if i + 1 >= len(fmt):
                raise BBxError(45, "DATE format ends with %")
            ind, j = fmt[i + 1], i + 2
            while ind != "p" and j < len(fmt) and fmt[j] in "zslpd":
                j += 1
            out.append(field(ind, fmt[i + 2:j]))
            i = j
        return "".join(out)

    def fn_argv(self, a):
        n = self._int(a[0])
        if not 0 <= n < len(self.argv):
            raise BBxError(47, f"ARGV({n})")
        return self.argv[n]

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
