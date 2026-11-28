"""Console and channel output, PRINT item handling."""

from decimal import Decimal
from .masks import format_mask, format_string_mask
from .values import TabMarker, fmt_num
from .files import Channel

from bbxgen.BBxParser import BBxParser

P = BBxParser  # short alias for parse-tree context classes


class OutputMixin:
    """Console and channel output, PRINT item handling."""

    MNEMONICS = {"CS": "\x1b[2J\x1b[H", "LF": "\n", "CR": "\r", "BEEP": "\a"}

    def _write_console(self, text: str):
        if not text:
            return
        self.out.write(text)
        if "\n" in text:
            self.console_col = len(text) - text.rfind("\n") - 1
        else:
            self.console_col += len(text)

    def _write_channel(self, ch: Channel, text: str):
        ch.fh.write(text)
        if "\n" in text:
            ch.col = len(text) - text.rfind("\n") - 1
        else:
            ch.col += len(text)

    def _item_value(self, item):
        """Value of one output item; `expr:mask` applies a STR() mask (WRITE page)."""
        val = self.visit(item.expr(0))
        if item.COLON() is not None:
            mask = self._str(self.visit(item.expr(1)))
            val = format_string_mask(val, mask) if isinstance(val, str) else format_mask(self._num(val), mask)
        return val

    def _do_print(self, plist, write, get_col, per_field_lf=False):
        """PRINT ends the list with one linefeed unless it ends with a comma; WRITE ends every field with one."""
        newline = True
        if plist is not None:
            for child in plist.getChildren():
                if isinstance(child, P.PrintItemContext):
                    newline = True
                    if child.MNEMONIC() is not None:
                        key = child.MNEMONIC().getText()[1:-1].upper()
                        write(self.MNEMONICS.get(key, ""))
                        continue
                    val = self._item_value(child)
                    if isinstance(val, TabMarker):
                        pad = val.column - get_col()
                        if pad > 0:
                            write(" " * pad)
                    elif isinstance(val, Decimal):
                        write(fmt_num(val))
                    else:
                        write(val)
                    if per_field_lf:
                        write("\n")
                else:  # separator token
                    newline = False
        if newline and not per_field_lf:
            write("\n")
