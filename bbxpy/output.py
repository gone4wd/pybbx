"""Console and channel output, PRINT item handling."""

from decimal import Decimal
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

    def _do_print(self, plist, write, get_col):
        newline = True
        if plist is not None:
            for child in plist.getChildren():
                if isinstance(child, P.PrintItemContext):
                    newline = True
                    if child.MNEMONIC() is not None:
                        key = child.MNEMONIC().getText()[1:-1].upper()
                        write(self.MNEMONICS.get(key, ""))
                        continue
                    val = self.visit(child.expr())
                    if isinstance(val, TabMarker):
                        pad = val.column - get_col()
                        if pad > 0:
                            write(" " * pad)
                    elif isinstance(val, Decimal):
                        write(fmt_num(val))
                    else:
                        write(val)
                else:  # separator token
                    newline = False
        if newline:
            write("\n")
