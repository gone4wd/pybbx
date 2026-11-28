"""Channels, I/O options, OPEN/CLOSE/SERIAL/MKEYED, keyed and text file statements."""

import os
import sqlite3
from typing import Any, Dict, Optional
from .errors import BBxError
from .files import KeyedStore, Channel
from bbxgen.BBxParser import BBxParser

P = BBxParser  # short alias for parse-tree context classes


class FileMixin:
    """Channels, I/O options, OPEN/CLOSE/SERIAL/MKEYED, keyed and text file statements."""

    def _ioopts(self, ctx):
        """Return (channel_number, options). ERR/END/DOM options keep raw label text."""
        ch = self._int(self.visit(ctx.expr()))
        opts: Dict[str, Any] = {}
        for o in ctx.ioOpt():
            key = (o.IDENT().getText() if o.IDENT() is not None else o.END().getText()).upper()
            if key in ("ERR", "END", "DOM"):
                opts[key] = o.expr().getText()
            else:
                opts[key] = self.visit(o.expr())
        return ch, opts

    def _guarded(self, opts: dict, action):
        try:
            return action()
        except BBxError as exc:
            if exc.code == 2 and "END" in opts:
                self._jump(self._resolve_label_text(opts["END"]))
                return None
            if exc.code == 11 and "DOM" in opts:
                self.err_code = exc.code
                self._jump(self._resolve_label_text(opts["DOM"]))
                return None
            if "ERR" in opts:
                self.err_code = exc.code
                self._jump(self._resolve_label_text(opts["ERR"]))
                return None
            raise

    def _channel(self, ch: int) -> Channel:
        c = self.channels.get(ch)
        if c is None:
            raise BBxError(14, f"channel {ch}")
        return c

    def _path(self, name: str) -> str:
        return name if os.path.isabs(name) else os.path.join(self.base_dir, name)

    def _close_channel(self, ch: int):
        c = self.channels.pop(ch, None)
        if c is None:
            return
        if c.kind == "text":
            c.fh.close()
        elif c.records is not None:
            c.records.close()

    def _close_all(self):
        for ch in list(self.channels):
            try:
                self._close_channel(ch)
            except OSError:
                pass

    def visitPrintFileStmt(self, ctx):
        """PRINT and WRITE are the same verb. Text channel: write text.
        Keyed channel: the expressions become one record stored under KEY=."""
        ch, opts = self._ioopts(ctx.ioOpts())

        def action():
            c = self._channel(ch)
            if c.kind == "keyed":
                plist = ctx.printList()
                items = [i for i in plist.printItem() if i.mnemonic() is None and i.atPos() is None] if plist else []
                values = [self._item_value(i) for i in items]
                c.records[self._key(opts, c)] = values
                return
            self._do_print(ctx.printList(), lambda t: self._write_channel(c, t), lambda: c.col,
                           per_field_lf=ctx.op.type == P.WRITE)
        self._guarded(opts, action)

    def visitInputFileStmt(self, ctx):
        ch, opts = self._ioopts(ctx.ioOpts())

        def action():
            c = self._channel(ch)
            if c.kind != "text":
                raise BBxError(17, f"channel {ch} is not a serial file")

            def read_line():
                line = c.fh.readline()
                if line == "":
                    raise BBxError(2, f"channel {ch}")
                return line.rstrip("\r\n")
            self._store_input(ctx.lvalueList().lvalue(), read_line)
        self._guarded(opts, action)

    def visitOpenStmt(self, ctx):
        """OPEN (ch{,MODE=str}) fileid. The file must exist (SERIAL / MKEYED create it)."""
        ch, opts = self._ioopts(ctx.ioOpts())
        name = self._str(self.visit(ctx.expr()))

        def action():
            if ch in self.channels:
                raise BBxError(15, f"channel {ch}")
            if "MODE" in opts and self._str(opts["MODE"]) != "":
                raise BBxError(152, f"unsupported MODE {self._str(opts['MODE'])!r}")
            path = self._path(name)
            if not os.path.isfile(path):
                raise BBxError(12, name)
            try:
                if KeyedStore.is_store(path):
                    c = Channel("keyed", path, "")
                    c.records = KeyedStore(path)
                    c.keysize = c.records.keysize
                else:
                    c = Channel("text", path, "")
                    c.fh = open(path, "r+", encoding="utf-8", newline="")
            except (OSError, KeyError, TypeError, sqlite3.Error) as exc:
                raise BBxError(17, str(exc))
            self.channels[ch] = c
        self._guarded(opts, action)

    def _create_file(self, ctx, keyed: bool):
        ca = ctx.createArgs()
        name = self._str(self.visit(ca.expr()))
        values, opts = [], {}
        for a in ca.createArg():
            if a.ioOpt() is not None:
                o = a.ioOpt()
                key = (o.IDENT().getText() if o.IDENT() is not None else o.END().getText()).upper()
                opts[key] = o.expr().getText() if key in ("ERR", "END", "DOM") else self.visit(o.expr())
            else:
                values.append(self.visit(a.expr()))

        def action():
            if "MODE" in opts and self._str(opts["MODE"]) != "":
                raise BBxError(152, f"unsupported MODE {self._str(opts['MODE'])!r}")
            path = self._path(name)
            if os.path.exists(path):
                raise BBxError(12, f"{name} already exists")
            keysize = None
            if keyed:
                if len(values) != 3:
                    raise BBxError(45, "MKEYED fileid,keysize,records,recsize is the supported form")
                keysize = self._int(values[0])
                if not 1 <= keysize <= 120:
                    raise BBxError(45, "MKEYED key size must be 1..120")
            elif len(values) not in (0, 2):
                raise BBxError(45, "SERIAL fileid{,records,recsize}")
            try:
                if keyed:
                    KeyedStore(path, keysize, create=True).close()
                else:
                    open(path, "w").close()
            except (OSError, sqlite3.Error) as exc:
                raise BBxError(17, str(exc))
        self._guarded(opts, action)

    def visitSerialStmt(self, ctx):
        self._create_file(ctx, keyed=False)

    def visitMkeyedStmt(self, ctx):
        self._create_file(ctx, keyed=True)

    def visitCloseStmt(self, ctx):
        ch, opts = self._ioopts(ctx.ioOpts())
        self._guarded(opts, lambda: self._close_channel(ch))

    def _key(self, opts: dict, c: Optional[Channel] = None) -> str:
        if "KEY" not in opts:
            raise BBxError(45, "KEY= is required")
        key = self._str(opts["KEY"])
        size = getattr(c, "keysize", None) if c is not None else None
        if size and len(key) > size:
            raise BBxError(45, f"key longer than the file's key size {size}")
        return key

    def visitRemoveStmt(self, ctx):
        ch, opts = self._ioopts(ctx.ioOpts())

        def action():
            c = self._channel(ch)
            if c.kind != "keyed":
                raise BBxError(17, f"channel {ch} is not a keyed file")
            key = self._key(opts)
            if key not in c.records:
                raise BBxError(11, key)
            del c.records[key]
        self._guarded(opts, action)

    def _pick_key(self, c: Channel, ch: int, opts: dict) -> str:
        """KEY=k selects a record; otherwise take the next one in key order."""
        if "KEY" in opts:
            key = self._key(opts)
            if key not in c.records:
                raise BBxError(11, key)
        else:
            key = c.records.next_key(c.last_key)
            if key is None:
                raise BBxError(2, f"channel {ch}")
        c.last_key = key
        return key

    def visitReadRecordStmt(self, ctx):
        """READ RECORD (ch[,KEY=k]) A$ : whole record into one string."""
        ch, opts = self._ioopts(ctx.ioOpts())

        def action():
            c = self._channel(ch)
            if c.kind == "keyed":
                key = self._pick_key(c, ch, opts)
                fields = c.records[key]
                if len(fields) != 1 or not isinstance(fields[0], str):
                    raise BBxError(26, f"record {key!r} was not written with WRITE RECORD")
                rec = fields[0]
            elif c.kind == "text":
                rec = c.fh.readline()
                if rec == "":
                    raise BBxError(2, f"channel {ch}")
                rec = rec.rstrip("\r\n")
            else:
                raise BBxError(17, f"channel {ch} is not open for input")
            self._assign(ctx.lvalue(), rec)
        self._guarded(opts, action)

    def visitWriteRecordStmt(self, ctx):
        """WRITE RECORD (ch[,KEY=k]) A$ : whole string as one record."""
        ch, opts = self._ioopts(ctx.ioOpts())
        rec = self._str(self.visit(ctx.expr()))

        def action():
            c = self._channel(ch)
            if c.kind == "keyed":
                c.records[self._key(opts, c)] = [rec]
            else:
                self._write_channel(c, rec + "\n")
        self._guarded(opts, action)

    def visitReadFileStmt(self, ctx):
        ch, opts = self._ioopts(ctx.ioOpts())

        def action():
            c = self._channel(ch)
            if c.kind != "keyed":
                raise BBxError(17, f"channel {ch} is not a keyed file")
            key = self._pick_key(c, ch, opts)
            if ctx.lvalueList() is None:
                return
            fields = c.records[key]
            for i, lv in enumerate(ctx.lvalueList().lvalue()):
                name = self._lvalue_name(lv)
                self._assign(lv, fields[i] if i < len(fields) else self._default(name))
        self._guarded(opts, action)
