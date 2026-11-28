"""Basic value types: numbers, tab markers, arrays and string templates."""

import re
from decimal import Decimal
from typing import Any, Dict
from .errors import BBxError


ZERO = Decimal(0)
ONE = Decimal(1)


def fmt_num(d: Decimal) -> str:
    if d == d.to_integral_value():
        return str(int(d))
    return format(d.normalize(), "f")


class TabMarker:
    def __init__(self, column: int):
        self.column = column


class BBxArray:
    """Array with a (low, high) bound per dimension; at most three dimensions (DIM page)."""

    MAX_DIMS = 3

    def __init__(self, bounds: tuple, is_string: bool, init=None):
        if not 1 <= len(bounds) <= self.MAX_DIMS:
            raise BBxError(45, "an array has one to three dimensions")
        for lo, hi in bounds:
            if hi < lo:
                raise BBxError(45, f"bad array bounds {lo}:{hi}")
        self.bounds = bounds
        self.is_string = is_string
        self.init = init if init is not None else ("" if is_string else ZERO)
        self.data: Dict[tuple, Any] = {}

    def _check(self, idx: tuple):
        if len(idx) != len(self.bounds):
            raise BBxError(41, "wrong number of subscripts")
        for i, (lo, hi) in zip(idx, self.bounds):
            if i < lo or i > hi:
                raise BBxError(41, f"index {i} outside {lo}:{hi}")

    def get(self, idx: tuple):
        self._check(idx)
        return self.data.get(idx, self.init)

    def set(self, idx: tuple, value):
        self._check(idx)
        self.data[idx] = value


class Template:
    """Fixed-width record layout: NAME:C(n) character, NAME:N(w) or N(w.d) numeric text."""

    FIELD = re.compile(
        r"^\s*([A-Za-z][A-Za-z0-9_]*)\s*:\s*([CcNn])\s*\(\s*(\d+)(?:\.(\d+))?\s*\)\s*$")

    def __init__(self, recvar: str, spec: str):
        self.recvar = recvar
        self.fields: Dict[str, tuple] = {}
        offset = 0
        for part in spec.split(","):
            m = self.FIELD.match(part)
            if m is None:
                raise BBxError(45, f"bad template field {part.strip()!r}")
            name, kind = m.group(1).upper(), m.group(2).upper()
            width = int(m.group(3))
            dec = int(m.group(4)) if m.group(4) is not None else None
            if width < 1:
                raise BBxError(45, f"field {name} needs a width of at least 1")
            if kind == "C" and dec is not None:
                raise BBxError(45, f"character field {name} cannot have decimals")
            if dec is not None and dec >= width:
                raise BBxError(45, f"field {name}: decimals must be fewer than the width")
            if name in self.fields:
                raise BBxError(45, f"duplicate field {name}")
            self.fields[name] = (kind, offset, width, dec)
            offset += width
        self.total = offset


def unquote(text: str) -> str:
    """Body of a string constant; a doubled quote stands for one quote."""
    return text[1:-1].replace('""', '"')
