"""STR() masks: numeric masks (Numeric Output page) and string masks (STR page)."""

from decimal import Decimal, ROUND_HALF_UP
from typing import List
from .errors import BBxError


def format_mask(value: Decimal, mask: str) -> str:
    """STR(n:mask) following the BASIS 'Numeric Output' page.

    0 digit, # digit with leading zeros suppressed, ',' comma (fill until a digit
    is placed), '-' sign, '+' sign, '$', '(' ')' negative parentheses, CR, DR,
    '*' (fill character if first, else literal), B (space). '-', '+', '$' and '('
    float to the last position where a '#' or ',' was replaced by the fill character.
    A null mask or a value too big for the mask is error 43.
    """
    if mask == "":
        raise BBxError(43, "null mask")
    fill = "*" if mask[0] == "*" else " "
    neg = value < 0
    if "." in mask:
        ipart, fpart = mask.split(".", 1)
    else:
        ipart, fpart = mask, None
    nfrac = sum(1 for c in fpart if c in "#0") if fpart is not None else 0
    q = abs(value).quantize(Decimal(1).scaleb(-nfrac), rounding=ROUND_HALF_UP)
    text = format(q, "f")
    int_digits, frac_digits = (text.split(".") + [""])[:2] if nfrac else (text, "")
    if int_digits == "0":
        int_digits = ""

    def tokens(part):
        out, i = [], 0
        while i < len(part):
            if part[i:i + 2] in ("CR", "DR"):
                out.append(part[i:i + 2]); i += 2
            else:
                out.append(part[i]); i += 1
        return out

    itoks = tokens(ipart)
    cells: List[str] = [""] * len(itoks)
    slots: List[int] = []          # positions where '#' or ',' became fill
    digits = list(int_digits)
    zero_left = False
    zl = []
    for t in itoks:
        zl.append(zero_left)
        if t == "0":
            zero_left = True
    for i in range(len(itoks) - 1, -1, -1):
        t = itoks[i]
        if t == "0":
            cells[i] = digits.pop() if digits else "0"
        elif t == "#":
            if digits:
                cells[i] = digits.pop()
            else:
                cells[i] = fill; slots.append(i)
        elif t == ",":
            if digits or zl[i]:
                cells[i] = ","
            else:
                cells[i] = fill; slots.append(i)
        elif t == "-":
            cells[i] = "-" if neg else fill
        elif t == "+":
            cells[i] = "-" if neg else "+"
        elif t == "(":
            cells[i] = "(" if neg else fill
        elif t == ")":
            cells[i] = ")" if neg else fill
        elif t == "CR":
            cells[i] = "CR" if neg else "  "
        elif t == "DR":
            cells[i] = "CR" if neg else "DR"
        elif t == "B":
            cells[i] = " "
        else:
            cells[i] = t   # $, *, and any other character represent themselves
    if digits:
        raise BBxError(43, "value too large for mask")
    # the first floating character moves to the last fill position
    for i, t in enumerate(itoks):
        if t in ("-", "+", "$", "("):
            if slots:
                dest = max(slots)
                if dest > i:
                    cells[dest], cells[i] = cells[i], fill
            break
    result = "".join(cells)
    if fpart is not None:
        fd = list(frac_digits)
        fout = []
        for t in tokens(fpart):
            if t in ("#", "0"):
                fout.append(fd.pop(0) if fd else "0")
            elif t == "-":
                fout.append("-" if neg else " ")
            elif t == "CR":
                fout.append("CR" if neg else "  ")
            elif t == "DR":
                fout.append("CR" if neg else "DR")
            elif t == "B":
                fout.append(" ")
            else:
                fout.append(t)
        point = "." if (nfrac or any(c.isdigit() for c in result)) else fill
        result += point + "".join(fout)
    return result


def format_string_mask(text: str, mask: str) -> str:
    """STR(string:mask): X any, a alpha, A alpha->upper, 0 digit, z alnum, Z alnum->upper."""
    src = list(text)
    out = []
    for m in mask:
        if m in "XaA0zZ":
            if not src:
                out.append(" ")
                continue
            c = src.pop(0)
            if m == "a" or m == "A":
                ok = c.isalpha()
            elif m == "0":
                ok = c.isdigit()
            elif m in "zZ":
                ok = c.isalnum()
            else:
                ok = c.isprintable()
            if not ok:
                raise BBxError(43, f"{c!r} does not fit mask character {m}")
            out.append(c.upper() if m in "AZ" else c)
        else:
            out.append(m)
    if src:
        raise BBxError(43, "string is longer than the mask")
    return "".join(out)
