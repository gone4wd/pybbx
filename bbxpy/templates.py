"""String template fields (R.NAME$ / R.AGE)."""

from decimal import Decimal, InvalidOperation, ROUND_HALF_UP
from .errors import BBxError
from .values import ZERO, fmt_num


class TemplateMixin:
    """String template fields (R.NAME$ / R.AGE)."""

    def _field_info(self, ref: str):
        prefix, fld = ref.split(".", 1)
        recvar = prefix.upper() + "$"
        tpl = self.templates.get(recvar)
        if tpl is None:
            raise BBxError(48, f"no template on {recvar}")
        fld = fld.upper()
        suffix = fld[-1] if fld[-1] in "$%" else ""
        base = fld[:-1] if suffix else fld
        if base not in tpl.fields:
            raise BBxError(48, f"{prefix.upper()}.{base}")
        kind, offset, width, dec = tpl.fields[base]
        if suffix == "%" or (kind == "C") != (suffix == "$"):
            want = "name$" if kind == "C" else "name (no suffix)"
            raise BBxError(26, f"field {base} is {'character' if kind == 'C' else 'numeric'}; write it as {want}")
        return recvar, kind, offset, width, dec

    def _get_field(self, ref: str):
        recvar, kind, offset, width, _ = self._field_info(ref)
        text = self._get_var(recvar)[offset: offset + width]
        if kind == "C":
            return text
        if text.strip() == "":
            return ZERO
        try:
            return Decimal(text.strip())
        except InvalidOperation:
            raise BBxError(26, f"field holds {text!r}, which is not a number")

    def _set_field(self, ref: str, value):
        recvar, kind, offset, width, dec = self._field_info(ref)
        if kind == "C":
            text = self._str(value)[:width].ljust(width)
        else:
            value = self._num(value)
            if dec is not None:
                value = value.quantize(Decimal(1).scaleb(-dec), rounding=ROUND_HALF_UP,
                                       context=self.ctx)
                text = format(value, "f")
            else:
                text = fmt_num(value)
            if len(text) > width:
                raise BBxError(45, f"{text} does not fit in a field of width {width}")
            text = text.rjust(width)
        rec = self._get_var(recvar)
        self._set_var(recvar, rec[:offset] + text + rec[offset + width:])

    def visitFieldRef(self, ctx):
        return self._get_field(ctx.FIELDREF().getText())
