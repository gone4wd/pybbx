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
        if ctx.STRING() is not None:
            self._write_console(unquote(ctx.STRING().getText()))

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
                dims = tuple(self._int(self.visit(e)) for e in item.exprList().expr())
                if any(d < 0 for d in dims):
                    raise BBxError(45, "negative dimension")
                self.arrays[name] = BBxArray(dims, self._is_str(name))
            else:  # DIM A$(n): fixed-length string
                if not self._is_str(name):
                    raise BBxError(45, "DIM X(n) is only for strings; use DIM X[n] for arrays")
                n = self._int(self.visit(item.expr()))
                if n < 0:
                    raise BBxError(45, "negative string length")
                self.strlen[name] = n
                self.globals[name] = " " * n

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
        if ctx.target() is None:
            self.data_ptr = 0
            return
        dest = self._resolve(ctx.target())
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
            raise BBxError(47, "RETRY without a trapped error")
        self._jump(self.err_pc)

    def visitPrecisionStmt(self, ctx):
        self._set_precision(self._int(self.visit(ctx.expr())))
