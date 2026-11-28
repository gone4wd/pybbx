"""Console and channel output, PRINT item handling."""

from decimal import Decimal
from .masks import format_mask, format_string_mask
from .errors import BBxError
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

    def _mnemonic_text(self, ctx) -> str:
        """Text for a mnemonic. Parameters are evaluated; only the plain ones below have output."""
        if ctx.exprList() is not None:
            for e in ctx.exprList().expr():
                self.visit(e)
        return self.MNEMONICS.get(ctx.MNEMONIC().getText()[1:-1].upper(), "")

    def _at_text(self, ctx, current_col: int) -> str:
        """@(col) pads to a column on the current line. @(col,row) moves the cursor with an
        ANSI escape when the console is a terminal and does nothing otherwise."""
        col = self._int(self.visit(ctx.expr(0)))
        if ctx.expr(1) is None:
            return " " * (col - current_col) if col > current_col else ""
        row = self._int(self.visit(ctx.expr(1)))
        isatty = getattr(self.out, "isatty", None)
        if isatty is not None and isatty():
            return f"\x1b[{row + 1};{col + 1}H"
        return ""

    def _item_value(self, item):
        """Value of one output item; `expr:mask` applies a STR() mask (WRITE page)."""
        val = self.visit(item.expr(0))
        if item.COLON() is not None:
            mask = self._str(self.visit(item.expr(1)))
            val = format_string_mask(val, mask) if isinstance(val, str) else format_mask(self._num(val), mask)
        return val

    def _print_one(self, child, write, get_col, per_field_lf: bool, depth: int = 0):
        """Output one print item: expression, mask, mnemonic, @(), array[ALL], * or IOL=."""
        if child.mnemonic() is not None:
            write(self._mnemonic_text(child.mnemonic()))
            return
        if child.atPos() is not None:
            write(self._at_text(child.atPos(), get_col()))
            return
        if child.ALL() is not None:
            for val in self._all_values(child.IDENT().getText().upper()):
                self._write_value(val, write, get_col, per_field_lf)
            return
        if child.STAR() is not None:  # null field: nothing to print; WRITE still ends the field
            if per_field_lf:
                write("\n")
            return
        if child.IOL() is not None:
            if depth > 50:
                raise BBxError(45, "IOLIST nesting too deep")
            for sub in self._iolist_items(child.target(), depth):
                self._print_one(sub, write, get_col, per_field_lf, depth + 1)
            return
        self._write_value(self._item_value(child), write, get_col, per_field_lf)

    @staticmethod
    def _write_value(val, write, get_col, per_field_lf: bool):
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

    def _do_print(self, plist, write, get_col, per_field_lf=False):
        """PRINT ends the list with one linefeed unless it ends with a comma; WRITE ends every field with one."""
        newline = True
        if plist is not None:
            for child in plist.getChildren():
                if isinstance(child, P.PrintItemContext):
                    newline = True
                    self._print_one(child, write, get_col, per_field_lf)
                else:  # separator token
                    newline = False
        if newline and not per_field_lf:
            write("\n")
