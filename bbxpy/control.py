"""Control flow: IF, FOR, WHILE, REPEAT, SWITCH, GOTO/GOSUB, DEF FN, END."""

from .errors import BBxError
from .values import ONE

from bbxgen.BBxParser import BBxParser

P = BBxParser  # short alias for parse-tree context classes


class ControlMixin:
    """Control flow: IF, FOR, WHILE, REPEAT, SWITCH, GOTO/GOSUB, DEF FN, END."""

    def _run_list(self, slist):
        for sctx in slist.statement():
            self.visit(sctx)
            if self.jumped or not self.running or self.frames[-1].returned:
                break

    def visitIfInlineStmt(self, ctx):
        lists = ctx.statementList()
        if self._truth(self.visit(ctx.expr())):
            self._run_list(lists[0])
        elif len(lists) == 2:
            self._run_list(lists[1])

    def visitIfBlockStmt(self, ctx):
        s = self.stmts[self.pc]
        if not self._truth(self.visit(ctx.expr())):
            if s.else_idx is not None:
                self._jump(s.else_idx + 1)
            else:
                self._jump(s.end_idx + 1)

    def visitElseStmt(self, ctx):
        self._jump(self.stmts[self.pc].end_idx + 1)

    def visitEndifStmt(self, ctx):
        pass

    def visitForStmt(self, ctx):
        s = self.stmts[self.pc]
        name = ctx.IDENT().getText().upper()
        start = self._num(self.visit(ctx.expr(0)))
        limit = self._num(self.visit(ctx.expr(1)))
        step = self._num(self.visit(ctx.expr(2))) if ctx.STEP() is not None else ONE
        if step == 0:
            raise BBxError(45, "FOR step cannot be zero")
        self._set_var(name, start)
        self.for_state[self.pc] = (limit, step)
        first = self._get_var(name)
        if (step > 0 and first > limit) or (step < 0 and first < limit):
            self._jump(s.end_idx + 1)

    def visitNextStmt(self, ctx):
        s = self.stmts[self.pc]
        for_idx = s.start_idx
        name = self.stmts[for_idx].ctx.IDENT().getText().upper()
        if for_idx not in self.for_state:
            raise BBxError(47, "NEXT reached without its FOR being executed")
        limit, step = self.for_state[for_idx]
        cur = self._get_var(name) + step
        self._set_var(name, cur)
        cur = self._get_var(name)
        if (step > 0 and cur <= limit) or (step < 0 and cur >= limit):
            self._jump(for_idx + 1)

    def visitWhileStmt(self, ctx):
        if not self._truth(self.visit(ctx.expr())):
            self._jump(self.stmts[self.pc].end_idx + 1)

    def visitWendStmt(self, ctx):
        self._jump(self.stmts[self.pc].start_idx)

    def visitRepeatStmt(self, ctx):
        pass

    def visitUntilStmt(self, ctx):
        if not self._truth(self.visit(ctx.expr())):
            self._jump(self.stmts[self.pc].start_idx + 1)

    def visitSwitchStmt(self, ctx):
        s = self.stmts[self.pc]
        value = self.visit(ctx.expr())
        default_idx = None
        for idx in s.cases:
            cctx = self.stmts[idx].ctx
            if isinstance(cctx, P.DefaultStmtContext):
                default_idx = idx
                continue
            cv = self.visit(cctx.expr())
            if type(cv) is type(value) and cv == value:
                self._jump(idx + 1)
                return
        if default_idx is not None:
            self._jump(default_idx + 1)
        else:
            self._jump(s.end_idx + 1)

    def visitCaseStmt(self, ctx): pass

    def visitDefaultStmt(self, ctx): pass

    def visitSwendStmt(self, ctx): pass

    def visitBreakStmt(self, ctx):
        self._jump(self.break_target[id(ctx)])

    def visitGotoStmt(self, ctx):
        self._jump(self._resolve(ctx.target()))

    def visitGosubStmt(self, ctx):
        dest = self._resolve(ctx.target())
        self.frames[-1].gosub.append(self.next_pc)
        self._jump(dest)

    def visitReturnStmt(self, ctx):
        frame = self.frames[-1]
        if ctx.expr() is not None:
            if not frame.is_func:
                raise BBxError(47, "RETURN with a value is only valid inside a function")
            frame.retval = self.visit(ctx.expr())
            frame.returned = True
        elif frame.gosub:
            self._jump(frame.gosub.pop())
        elif frame.is_func:
            frame.returned = True
        else:
            raise BBxError(47, "RETURN without GOSUB")

    def visitOnStmt(self, ctx):
        n = self._int(self.visit(ctx.expr()))
        targets = ctx.target()
        if 1 <= n <= len(targets):
            dest = self._resolve(targets[n - 1])
            if ctx.GOSUB() is not None:
                self.frames[-1].gosub.append(self.next_pc)
            self._jump(dest)

    def visitDefInlineStmt(self, ctx): pass

    def visitDefBlockStmt(self, ctx):
        self._jump(self.stmts[self.pc].end_idx + 1)

    def visitFnendStmt(self, ctx):
        frame = self.frames[-1]
        if not frame.is_func:
            raise BBxError(47, "FNEND reached outside a function")
        frame.returned = True

    def visitEndStmt(self, ctx):
        self.running = False

    def visitStopStmt(self, ctx):
        self.running = False
