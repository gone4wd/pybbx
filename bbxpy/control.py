"""Control flow: IF, FOR, WHILE, REPEAT, SWITCH, GOTO/GOSUB, DEF FN, END."""

from .errors import BBxError
from .values import ONE

from bbxgen.BBxParser import BBxParser

P = BBxParser  # short alias for parse-tree context classes


class ControlMixin:
    """Control flow: IF, FOR, WHILE, REPEAT, SWITCH, GOTO/GOSUB, DEF FN, END."""

    def _run_list(self, slist):
        stmts = slist.statement()
        self._rest.append(None)
        try:
            for i, sctx in enumerate(stmts):
                self._rest[-1] = stmts[i + 1:]
                self.visit(sctx)
                if self.jumped or not self.running or self.frames[-1].returned:
                    break
        finally:
            self._rest.pop()

    def _gosub_entry(self):
        """Return point for GOSUB: the next line, plus the statements still to run on the
        current line when the GOSUB sits inside an inline IF."""
        rest = [c for part in reversed(self._rest) if part for c in part]
        return (self.next_pc, rest)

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
        name = ctx.IDENT().getText().upper()
        start = self._num(self.visit(ctx.expr(0)))
        limit = self._num(self.visit(ctx.expr(1)))
        step = self._num(self.visit(ctx.expr(2))) if ctx.STEP() is not None else ONE
        if step == 0:
            raise BBxError(45, "FOR step cannot be zero")
        self._set_var(name, start)
        self.for_state[self.pc] = (limit, step)
        # The loop test happens at NEXT, so the body always runs at least once (FOR page).

    def visitNextStmt(self, ctx):
        s = self.stmts[self.pc]
        for_idx = s.start_idx
        name = self.stmts[for_idx].ctx.IDENT().getText().upper()
        if for_idx not in self.for_state:
            raise BBxError(49, "NEXT reached without its FOR being executed")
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
        """CASE labels are compared in order; CASE DEFAULT matches when reached, so a DEFAULT
        placed before a matching value runs first (SWITCH page)."""
        s = self.stmts[self.pc]
        value = self.visit(ctx.expr())
        for idx in s.cases:
            cctx = self.stmts[idx].ctx
            if isinstance(cctx, P.DefaultStmtContext):
                self._jump(idx + 1)
                return
            cv = self.visit(cctx.expr())
            if type(cv) is type(value) and cv == value:
                self._jump(idx + 1)
                return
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
        self.frames[-1].gosub.append(self._gosub_entry())
        self._jump(dest)

    def visitReturnStmt(self, ctx):
        frame = self.frames[-1]
        if ctx.expr() is not None:
            if not frame.is_func:
                raise BBxError(49, "RETURN with a value is only valid inside a function")
            frame.retval = self.visit(ctx.expr())
            frame.returned = True
        elif frame.gosub:
            idx, rest = frame.gosub.pop()
            self._jump(idx)
            if rest:  # finish the inline IF line that made the GOSUB
                self.jumped = False
                for sctx in rest:
                    self.visit(sctx)
                    if self.jumped or not self.running:
                        break
                if not self.jumped:
                    self._jump(idx)
        elif frame.is_func:
            frame.returned = True
        else:
            raise BBxError(49, "RETURN without GOSUB")

    def visitOnStmt(self, ctx):
        """ON int GOTO/GOSUB (ON page): int<=0 takes the first target, 1 the second, and a value
        past the end takes the last. A non-integer value is error 41."""
        val = self._num(self.visit(ctx.expr()))
        if val != val.to_integral_value():
            raise BBxError(41, "ON needs an integer")
        n = int(val)
        targets = ctx.target()
        dest = self._resolve(targets[min(max(n, 0), len(targets) - 1)])
        if ctx.GOSUB() is not None:
            self.frames[-1].gosub.append(self._gosub_entry())
        self._jump(dest)

    def visitExittoStmt(self, ctx):
        """EXITTO lineref: leave a loop or subroutine early. Loops keep no shared stack here,
        so this is a branch (see EXTENSIONS.md)."""
        self._jump(self._resolve(ctx.target()))

    def visitDefInlineStmt(self, ctx): pass

    def visitDefBlockStmt(self, ctx):
        self._jump(self.stmts[self.pc].end_idx + 1)

    def visitFnendStmt(self, ctx):
        # DEF page: executing FNEND is never valid (error 24)
        raise BBxError(24, "FNEND reached; a function must RETURN")

    def visitFnerrStmt(self, ctx):
        """FNERR n: raise error n at the point the function was called (DEF page)."""
        if not self.frames[-1].is_func:
            raise BBxError(49, "FNERR is only valid inside a function")
        raise BBxError(self._int(self.visit(ctx.expr())), "FNERR")

    def visitEndStmt(self, ctx):
        self.running = False

    def visitStopStmt(self, ctx):
        self.running = False
