"""Loading: parse the source, flatten it into statements, link blocks."""

from decimal import Decimal
from typing import List
from antlr4 import CommonTokenStream, InputStream
from bbxgen.BBxLexer import BBxLexer
from .errors import BBxSyntaxError, _CollectingErrorListener
from .program import Stmt, Func

from bbxgen.BBxParser import BBxParser

P = BBxParser  # short alias for parse-tree context classes
from .values import unquote


class LoaderMixin:
    """Loading: parse the source, flatten it into statements, link blocks."""

    _BLOCK_ONLY = (
        P.IfBlockStmtContext, P.ElseStmtContext, P.EndifStmtContext,
        P.ForStmtContext, P.NextStmtContext, P.WhileStmtContext,
        P.WendStmtContext, P.RepeatStmtContext, P.UntilStmtContext,
        P.SwitchStmtContext, P.CaseStmtContext, P.DefaultStmtContext,
        P.SwendStmtContext, P.DefInlineStmtContext, P.DefBlockStmtContext,
        P.FnendStmtContext, P.DataStmtContext,
    )

    def parse(self, source: str):
        if not source.endswith("\n"):
            source += "\n"
        listener = _CollectingErrorListener()
        lexer = BBxLexer(InputStream(source))
        lexer.removeErrorListeners()
        lexer.addErrorListener(listener)
        parser = BBxParser(CommonTokenStream(lexer))
        parser.removeErrorListeners()
        parser.addErrorListener(listener)
        tree = parser.program()
        if listener.errors:
            raise BBxSyntaxError("; ".join(listener.errors[:10]))
        return tree, parser

    def load(self, source: str):
        self._reset_state()
        tree, _ = self.parse(source)
        self._flatten(tree)
        self._link_blocks()

    def _flatten(self, tree):
        for ln in tree.line():
            slist = ln.statementList()
            if ln.lineNumber() is not None:
                self.lines[int(ln.lineNumber().getText())] = len(self.stmts)
            if ln.label() is not None:
                self.labels[ln.label().IDENT().getText().upper()] = len(self.stmts)
            if slist is None:
                continue
            for sctx in slist.statement():
                idx = len(self.stmts)
                self.stmts.append(Stmt(sctx, sctx.start.line))
                self._collect(sctx, idx)

    def _collect(self, sctx, idx: int):
        """Register DATA items and DEF functions; validate inline IF bodies."""
        if isinstance(sctx, P.DataStmtContext):
            self.data_marks.append((idx, len(self.data)))
            for item in sctx.dataItem():
                if item.STRING() is not None:
                    self.data.append(unquote(item.STRING().getText()))
                else:
                    val = Decimal(item.NUMBER().getText())
                    self.data.append(-val if item.MINUS() is not None else val)
        elif isinstance(sctx, P.DefInlineStmtContext):
            name = sctx.FNNAME().getText().upper()
            params = self._params(sctx.paramList())
            self.functions[name] = Func(name, params, expr=sctx.expr())
        elif isinstance(sctx, P.DefBlockStmtContext):
            name = sctx.FNNAME().getText().upper()
            params = self._params(sctx.paramList())
            self.functions[name] = Func(name, params, body_start=idx + 1)
        elif isinstance(sctx, P.IfInlineStmtContext):
            for lst in sctx.statementList():
                for inner in lst.statement():
                    self._check_inline(inner)

    def _check_inline(self, sctx):
        if isinstance(sctx, self._BLOCK_ONLY):
            raise BBxSyntaxError(
                f"line {sctx.start.line}: {sctx.start.text.upper()} cannot appear "
                "inside a single-line IF ... THEN"
            )
        if isinstance(sctx, P.IfInlineStmtContext):
            for lst in sctx.statementList():
                for inner in lst.statement():
                    self._check_inline(inner)

    @staticmethod
    def _params(plist) -> List[str]:
        if plist is None:
            return []
        return [t.getText().upper() for t in plist.IDENT()]

    def _inline_breaks(self, sctx) -> list:
        found = []
        if isinstance(sctx, P.BreakStmtContext):
            found.append(sctx)
        elif isinstance(sctx, P.IfInlineStmtContext):
            for lst in sctx.statementList():
                for inner in lst.statement():
                    found.extend(self._inline_breaks(inner))
        return found

    def _link_blocks(self):
        stack: List[dict] = []

        def err(stmt: Stmt, msg: str):
            raise BBxSyntaxError(f"line {stmt.line}: {msg}")

        def pop(stmt: Stmt, kind: str, closer: str) -> dict:
            if not stack or stack[-1]["kind"] != kind:
                err(stmt, f"{closer} without matching {kind.upper()}")
            return stack.pop()

        def close_breaks(entry: dict, close_idx: int):
            for b in entry["breaks"]:
                self.break_target[id(b)] = close_idx + 1

        for i, s in enumerate(self.stmts):
            c = s.ctx
            if isinstance(c, P.IfBlockStmtContext):
                stack.append({"kind": "if", "idx": i, "breaks": []})
            elif isinstance(c, P.ElseStmtContext):
                if not stack or stack[-1]["kind"] != "if":
                    err(s, "ELSE without matching IF")
                top = self.stmts[stack[-1]["idx"]]
                if top.else_idx is not None:
                    err(s, "duplicate ELSE")
                top.else_idx = i
                stack[-1]["else"] = i
            elif isinstance(c, P.EndifStmtContext):
                entry = pop(s, "if", "ENDIF")
                self.stmts[entry["idx"]].end_idx = i
                if "else" in entry:
                    self.stmts[entry["else"]].end_idx = i
            elif isinstance(c, P.WhileStmtContext):
                stack.append({"kind": "while", "idx": i, "breaks": []})
            elif isinstance(c, P.WendStmtContext):
                entry = pop(s, "while", "WEND")
                self.stmts[entry["idx"]].end_idx = i
                s.start_idx = entry["idx"]
                close_breaks(entry, i)
            elif isinstance(c, P.RepeatStmtContext):
                stack.append({"kind": "repeat", "idx": i, "breaks": []})
            elif isinstance(c, P.UntilStmtContext):
                entry = pop(s, "repeat", "UNTIL")
                s.start_idx = entry["idx"]
                close_breaks(entry, i)
            elif isinstance(c, P.ForStmtContext):
                stack.append({"kind": "for", "idx": i, "breaks": []})
            elif isinstance(c, P.NextStmtContext):
                entry = pop(s, "for", "NEXT")
                for_stmt = self.stmts[entry["idx"]]
                if c.IDENT() is not None:
                    want = for_stmt.ctx.IDENT().getText().upper()
                    if c.IDENT().getText().upper() != want:
                        err(s, f"NEXT {c.IDENT().getText()} does not match FOR {want}")
                for_stmt.end_idx = i
                s.start_idx = entry["idx"]
                close_breaks(entry, i)
            elif isinstance(c, P.SwitchStmtContext):
                stack.append({"kind": "switch", "idx": i, "breaks": [], "cases": []})
            elif isinstance(c, (P.CaseStmtContext, P.DefaultStmtContext)):
                if not stack or stack[-1]["kind"] != "switch":
                    err(s, "CASE/DEFAULT outside SWITCH")
                stack[-1]["cases"].append(i)
            elif isinstance(c, P.SwendStmtContext):
                entry = pop(s, "switch", "SWEND")
                sw = self.stmts[entry["idx"]]
                sw.cases = entry["cases"]
                sw.end_idx = i
                close_breaks(entry, i)
            elif isinstance(c, P.DefBlockStmtContext):
                stack.append({"kind": "def", "idx": i, "breaks": []})
            elif isinstance(c, P.FnendStmtContext):
                entry = pop(s, "def", "FNEND")
                self.stmts[entry["idx"]].end_idx = i
            elif isinstance(c, (P.BreakStmtContext, P.IfInlineStmtContext)):
                breaks = self._inline_breaks(c)
                if breaks:
                    owner = next(
                        (e for e in reversed(stack)
                         if e["kind"] in ("switch", "while", "repeat", "for")),
                        None,
                    )
                    if owner is None:
                        err(s, "BREAK outside a loop or SWITCH")
                    owner["breaks"].extend(breaks)

        if stack:
            top = stack[-1]
            err(self.stmts[top["idx"]], f"{top['kind'].upper()} is never closed")
