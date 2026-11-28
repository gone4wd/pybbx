"""Assignment, console I/O, DIM, DATA/READ, error handling and PRECISION statements."""

from decimal import Decimal, InvalidOperation
from .errors import BBxError
from .values import BBxArray, Template, fmt_num, unquote

from bbxgen.BBxParser import BBxParser

P = BBxParser  # short alias for parse-tree context classes


class StatementMixin:
    """Assignment, console I/O, DIM, DATA/READ, error handling and PRECISION statements."""

    def visitAssignStmt(self, ctx):
        self._assign(ctx.lvalue(), self.visit(ctx.expr()))

    def visitPrintStmt(self, ctx):
        self._do_print(ctx.printList(), self._write_console, lambda: self.console_col,
                       per_field_lf=ctx.op.type == P.WRITE)

    def _store_input(self, lvalues, read_line):
        for lv in lvalues:
            line = read_line()
            name = self._lvalue_name(lv)
            if self._is_str(name):
                self._assign(lv, line)
            else:
                try:
                    self._assign(lv, Decimal(line.strip()))
                except InvalidOperation:
                    raise BBxError(26, f"not a number: {line!r}")

    @staticmethod
    def _lvalue_name(lv) -> str:
        if isinstance(lv, P.FieldLvalueContext):
            return lv.FIELDREF().getText().split(".", 1)[1].upper()
        return lv.IDENT().getText().upper()

    def visitInputStmt(self, ctx):
        for prompt in ctx.inputPrompt():
            if prompt.STRING() is not None:
                self._write_console(unquote(prompt.STRING().getText()))
            elif prompt.mnemonic() is not None:
                self._write_console(self._mnemonic_text(prompt.mnemonic()))
            else:
                self._write_console(self._at_text(prompt.atPos(), self.console_col))

        def read_line():
            self.out.flush() if hasattr(self.out, "flush") else None
            line = self.inp.readline()
            if line == "":
                raise BBxError(2, "end of input")
            self.console_col = 0
            return line.rstrip("\r\n")
        self._store_input(ctx.lvalueList().lvalue(), read_line)

    def visitDimStmt(self, ctx):
        for item in ctx.dimItem():
            name = item.IDENT().getText().upper()
            if isinstance(item, P.DimTemplateContext):
                if not self._is_str(name):
                    raise BBxError(45, "a template goes on a string variable, e.g. DIM A$:\"...\"")
                spec = self._str(self.visit(item.expr()))
                tpl = Template(name, spec)
                self.templates[name] = tpl
                self.strlen[name] = tpl.total
                self.globals[name] = " " * tpl.total
            elif isinstance(item, P.DimArrayContext):
                bounds = []
                for r in item.dimRange():
                    if r.expr(1) is not None:
                        bounds.append((self._int(self.visit(r.expr(0))), self._int(self.visit(r.expr(1)))))
                    else:
                        bounds.append((0, self._int(self.visit(r.expr(0)))))
                init = None
                if self._is_str(name) and len(item.expr()) > 0:
                    # S$[...](len{,fill}): each element starts as a string of len fill characters
                    length = self._int(self.visit(item.expr(0)))
                    fill = self._str(self.visit(item.expr(1)))[:1] if len(item.expr()) > 1 else " "
                    if length < 0:
                        raise BBxError(45, "negative string length")
                    init = (fill or " ") * length
                self.arrays[name] = BBxArray(tuple(bounds), self._is_str(name), init)
            else:  # DIM A$(n{,fill}): simple string; DIM A(n): numeric array (parentheses accepted, DIM page)
                n = self._int(self.visit(item.expr(0)))
                if not self._is_str(name):
                    if len(item.expr()) > 1:
                        raise BBxError(45, "a numeric array takes only a size")
                    self.arrays[name] = BBxArray(((0, n),), False)
                    continue
                if n < 0:
                    raise BBxError(45, "negative string length")
                fill = " "
                if len(item.expr()) > 1:
                    fill = self._str(self.visit(item.expr(1)))[:1] or " "
                self.strlen[name] = n
                self.globals[name] = fill * n

    def visitDataStmt(self, ctx):
        pass

    def visitReadDataStmt(self, ctx):
        for lv in ctx.lvalueList().lvalue():
            if self.data_ptr >= len(self.data):
                raise BBxError(46)
            item = self.data[self.data_ptr]
            self.data_ptr += 1
            name = self._lvalue_name(lv)
            if self._is_str(name) and isinstance(item, Decimal):
                item = fmt_num(item)
            self._assign(lv, item)

    def visitRestoreStmt(self, ctx):
        """RESTORE lineref / RESTORE 0 (RESTORE page): the line need not exist or hold DATA;
        reading resumes with the next DATA item at or after it."""
        t = ctx.target()
        if t is None or (t.NUMBER() is not None and Decimal(t.NUMBER().getText()) == 0):
            self.data_ptr = 0
            return
        if t.NUMBER() is not None:
            num = int(Decimal(t.NUMBER().getText()))
            later = [idx for n, idx in self.lines.items() if n >= num]
            dest = min(later) if later else len(self.stmts)
        else:
            dest = self._resolve(t)
        self.data_ptr = sum(
            len(self.stmts[i].ctx.dataItem()) for i, _ in self.data_marks if i < dest
        )

    def visitSeterrStmt(self, ctx):
        t = ctx.target()
        if t.NUMBER() is not None and Decimal(t.NUMBER().getText()) == 0:
            self.err_target = None
        else:
            self.err_target = self._resolve(t)

    def visitRetryStmt(self, ctx):
        if self.err_pc is None:
            raise BBxError(49, "RETRY without a trapped error")
        self.err_target = self.seterr_saved  # RETRY restores the SETERR saved when the branch was taken
        self._jump(self.err_pc)

    def visitPrecisionStmt(self, ctx):
        self._set_precision(self._int(self.visit(ctx.expr())))
