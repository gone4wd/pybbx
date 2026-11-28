"""Calling-program verbs: CALL, ENTER, EXIT, RUN, RELEASE, RESET, WAIT.

A CALL runs the called program in a fresh task state (variables, SETERR, RETRY information,
GOSUB/loop stacks, DATA, precision) while channels and the console stay shared (CALL page).
The caller's state is saved first and restored on the way out. By-reference arguments are
copied in at ENTER and copied back when the called program returns; X[ALL] arrays are shared."""

import io
import os
from decimal import Decimal
from . import ir
from .errors import BBxError, BBxRuntimeError, BBxSyntaxError
from .program import Frame

from .ir import P


# Everything that makes up one program's task state. Channels and the console are not here.
TASK_ATTRS = (
    "stmts", "labels", "lines", "functions", "break_target", "data", "data_marks", "data_ptr",
    "globals", "arrays", "strlen", "templates", "frames", "for_state", "prec", "qexp", "ctx",
    "err_code", "err_target", "err_pc", "seterr_saved", "pc", "next_pc", "jumped", "running",
    "_rest", "call_args", "call_caller", "entered", "linked", "exit_code",
)

MAX_CALL_DEPTH = 100


class CallMixin:
    """CALL, ENTER, EXIT, RUN, RELEASE, RESET and WAIT."""

    # ---- loading and switching task state -------------------------------------------------

    def _read_program(self, spec: str):
        """Parse the file named by `file{::label}`; nothing is changed if this fails."""
        name, _, label = spec.partition("::")
        path = self._path(name)
        if not os.path.isfile(path):
            raise BBxError(12, name)
        try:
            with open(path, "rb") as fh:
                raw = fh.read()
            if raw.startswith(ir.MAGIC):  # a compiled program
                tree = ir.load(io.BytesIO(raw))
            else:
                tree = self.compile(raw.decode("utf-8"))
        except (BBxSyntaxError, ValueError) as exc:
            raise BBxError(45, f"{name}: {exc}")
        return tree, label.strip().upper()

    def _snapshot(self) -> dict:
        return {a: getattr(self, a) for a in TASK_ATTRS}

    def _restore(self, snap: dict):
        for a, v in snap.items():
            setattr(self, a, v)

    def _install(self, tree):
        """Replace the program and task state; channels and the inline-IF stack object stay."""
        channels, rest = self.channels, self._rest
        self._reset_state()
        self.channels, self._rest = channels, rest
        try:
            self._flatten(tree)
            self._link_blocks()
        except BBxSyntaxError as exc:
            raise BBxError(45, str(exc))

    def _entry_point(self, label: str) -> int:
        if not label:
            return 0
        if label not in self.labels:
            raise BBxError(21, label)
        return self.labels[label]

    # ---- CALL / ENTER / EXIT --------------------------------------------------------------

    @staticmethod
    def _opt_key(o) -> str:
        return (o.IDENT().getText() if o.IDENT() is not None else o.END().getText()).upper()

    def _plain_var(self, e):
        """Name when the argument is a bare simple variable (passed by reference), else None."""
        if isinstance(e, P.PrimaryExprContext) and isinstance(e.primary(), P.VariableContext):
            name = e.primary().IDENT().getText().upper()
            if name not in ("ERR", "TIM", "DAY") and name not in self.arrays:
                return name
        return None

    def visitCallStmt(self, ctx):
        spec = self._str(self.visit(ctx.expr()))
        opts = {}
        for a in ctx.callArg():
            if isinstance(a, P.CallOptContext):
                key = self._opt_key(a.ioOpt())
                if key != "ERR":
                    raise BBxError(45, f"CALL accepts only ERR=, not {key}=")
                opts["ERR"] = a.ioOpt().expr().getText()

        def action():
            args, seen = [], set()
            for a in ctx.callArg():
                if isinstance(a, P.CallOptContext):
                    continue
                if isinstance(a, P.CallAllContext):
                    name = a.IDENT().getText().upper()
                    if ("a", name) in seen:
                        raise BBxError(45, f"{name}[ALL] passed twice")
                    seen.add(("a", name))
                    args.append(("all", name, self.arrays.get(name)))
                    continue
                e = a.expr()
                name = self._plain_var(e)
                if name is not None:
                    if name in seen:
                        raise BBxError(45, f"{name} passed by reference twice")
                    seen.add(name)
                    args.append(("ref", name, self._get_var(name)))
                else:
                    args.append(("val", None, self.visit(e)))
            self._call(spec, args)
        self._guarded(opts, action)

    def _call(self, spec: str, args: list):
        if len(self.call_stack) >= MAX_CALL_DEPTH:
            raise BBxError(45, "CALL nesting too deep")
        tree, label = self._read_program(spec)
        snap = self._snapshot()
        error, exit_code, copy_back = None, 0, []
        self.call_stack.append(spec)
        try:
            self._install(tree)
            self.call_args, self.call_caller = args, snap
            self._set_precision(snap["prec"])  # CALL page: precision is saved and restored, not reset
            start = self._entry_point(label)
            self.running = True
            self.frames = [Frame()]
            try:
                self._run(start, self.frames[0], top=True)
            except BBxRuntimeError as exc:  # an untrapped error leaves the call as that error
                cause = exc.__cause__
                error = cause if isinstance(cause, BBxError) else BBxError(exc.code, str(exc))
            exit_code = self.exit_code
            copy_back = [(caller, self._get_var(callee)) for caller, callee in self.linked]
        except BBxError as exc:
            error = exc
        finally:
            self.call_stack.pop()
            self._restore(snap)
        for name, value in copy_back:
            self._set_var(name, value)
        if self.released:
            self.running = False
        if error is not None:
            raise error
        if exit_code:
            raise BBxError(exit_code, "EXIT")

    def visitEnterStmt(self, ctx):
        items, opts = [], {}
        for a in ctx.enterArg():
            if isinstance(a, P.EnterOptContext):
                key = self._opt_key(a.ioOpt())
                if key != "ERR":
                    raise BBxError(45, f"ENTER accepts only ERR=, not {key}=")
                opts["ERR"] = a.ioOpt().expr().getText()
            elif isinstance(a, P.EnterAllContext):
                items.append(("all", a.IDENT().getText().upper()))
            else:
                items.append(("var", a.IDENT().getText().upper()))
        self._guarded(opts, lambda: self._enter(items))

    def _enter(self, items: list):
        if self.entered:
            raise BBxError(49, "a CALL can execute only one ENTER")
        self.entered = True  # an attempted ENTER cannot be retried (ENTER page)
        args = self.call_args
        if args is None:
            if items:
                raise BBxError(49, "ENTER with arguments needs a CALL")
            return
        if not items:  # share every variable with the caller
            if args:
                raise BBxError(45, "the caller passed arguments, so ENTER needs a list")
            if self.globals or self.arrays or self.strlen or self.templates:
                raise BBxError(49, "ENTER must come before the program creates data")
            caller = self.call_caller
            self.globals, self.arrays = caller["globals"], caller["arrays"]
            self.strlen, self.templates = caller["strlen"], caller["templates"]
            return
        if len(items) != len(args):
            raise BBxError(45, f"ENTER lists {len(items)} variables but CALL passed {len(args)}")
        seen = set()
        for (kind, name), (akind, aname, value) in zip(items, args):
            if name in seen:
                raise BBxError(45, f"{name} appears twice in ENTER")
            seen.add(name)
            is_str = name.endswith("$")
            if kind == "all":
                if akind != "all" or aname.endswith("$") != is_str:
                    raise BBxError(26, f"{name}[ALL] does not match the CALL argument")
                if value is not None:
                    self.arrays[name] = value  # shared with the caller
                continue
            if akind == "all" or is_str != isinstance(value, str):
                raise BBxError(26, f"{name} does not match the CALL argument")
            if name.endswith("%"):
                whole = akind == "val" and value == value.to_integral_value()
                if not (whole or (akind == "ref" and aname.endswith("%"))):
                    raise BBxError(26, f"{name} needs an integer argument")
            elif akind == "ref" and aname.endswith("%"):
                raise BBxError(26, f"{name} is numeric but the argument is an integer variable")
            self._set_var(name, value)
            if akind == "ref":
                self.linked.append((aname, name))

    def visitExitStmt(self, ctx):
        """EXIT {int}: return to the caller, which sees int as an error (127 = escape).
        Run directly, the program simply ends."""
        n = 0 if ctx.expr() is None else self._int(self.visit(ctx.expr()))
        if not 0 <= n <= 255:
            raise BBxError(45, "EXIT number must be 0..255")
        self.exit_code = n
        self.running = False

    # ---- RUN / RELEASE / RESET / WAIT -----------------------------------------------------

    def visitRunStmt(self, ctx):
        """RUN fileid{::label}: replace the program and start it (channels stay open)."""
        if ctx.expr() is None:
            raise BBxError(49, "RUN without a program name is a console-mode command")
        spec = self._str(self.visit(ctx.expr()))
        opts = {}
        if ctx.ioOpt() is not None:
            if self._opt_key(ctx.ioOpt()) != "ERR":
                raise BBxError(45, "RUN accepts only ERR=")
            opts["ERR"] = ctx.ioOpt().expr().getText()

        def action():
            if len(self.frames) > 1:
                raise BBxError(49, "RUN inside a function")
            tree, label = self._read_program(spec)
            snap = self._snapshot()
            try:
                self._install(tree)
                start = self._entry_point(label)
            except BBxError:
                self._restore(snap)
                raise
            self.running = True
            self.frames = [Frame()]
            self._jump(start)
        self._guarded(opts, action)

    def visitReleaseStmt(self, ctx):
        """RELEASE leaves the whole run, callers included. The base page was not reachable, so
        this follows the BBj page's description of exiting (see EXTENSIONS.md)."""
        self.released = True
        self.running = False

    def visitResetStmt(self, ctx):
        """RESET (RESET page): zero ERR, SETERR and RETRY information, forget GOSUB and loops,
        restore the default precision. Files and variables are left alone."""
        self.err_code = 0
        self.err_target = None
        self.err_pc = None
        self.seterr_saved = None
        self.frames[-1].gosub.clear()
        self.for_state.clear()
        self._set_precision(self.default_prec)

    def visitWaitStmt(self, ctx):
        """WAIT int: pause that many seconds (WAIT page: 0 to 255, longer allowed here)."""
        n = self._int(self.visit(ctx.expr()))
        if n < 0:
            raise BBxError(45, "WAIT needs zero or more seconds")
        if hasattr(self.out, "flush"):
            self.out.flush()
        self.sleep(n)
