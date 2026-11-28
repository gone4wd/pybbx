# AGENTS.md — onboarding for a new agent

A BBx (BASIS Business BASIC) interpreter in Python, parsed with ANTLR. Repo: github.com/gone4wd/pybbx (branch `main`). It is BBx-inspired, not a verified clone: behaviour is checked against the BASIS help pages (documentation.basis.cloud), and anything that isn't documented BBx must be recorded in `EXTENSIONS.md`.

## Standing rules from the owner (Phil)
- **If he asks a question, create a plan item (TaskCreate) and explain it. Do not start working on it until he says so.** Requests phrased as instructions ("do #17", "add X") are work orders; questions are not.
- Keep the docs current as part of every change: `EXTENSIONS.md` (non-BBx behaviour and any error number or choice you invented), `GAPS.md` (gap analysis, numbered tasks), `README.md`. `CURSOR.md` holds the cursor-addressing requirements.
- Commit and push to `origin main` after finishing work. Commit messages end with the attribution lines the session gives you.
- Be honest about what is verified: say when a behaviour comes from a docs page, and when it is your own choice.

## Run and test

    pip install -r requirements.txt
    python bbx_interpreter.py examples/hello.bbx
    python bbx_interpreter.py --tree prog.bbx        # print the parse tree
    python -m pytest -q tests                        # 229 tests at last run; all must pass

Delete stray `examples/*.dat` files before re-running examples (MKEYED fails if the file exists). `inventory/` is a small demo app with its own README.

## Layout
- `grammar/BBxLexer.g4`, `grammar/BBxParser.g4` — the grammars. New keywords go in the lexer **before** `IDENT`.
- `bbxgen/` — generated parser, checked in. Regenerate with `sh build_parser.sh` (uses antlr-ng via npm, no Java) after any grammar edit, then run the tests.
- `bbxpy/` — the interpreter as mixins combined in `interpreter.py`:
  - `loader.py` parse, flatten into a statement list, link blocks; `runtime.py` run loop, variables, PRECISION, error branching
  - `expressions.py`, `builtins.py`, `templates.py`, `masks.py` — expressions, functions, templates, string masks
  - `control.py` — IF/FOR/WHILE/SWITCH/GOSUB/ON/DEF FN/END; `statements.py` — assignment, INPUT, DIM, DATA, SETERR
  - `iolist.py` — item lists, IOLIST, verify options; `output.py`, `fileio.py`, `files.py` — output, channels, SQLite-backed keyed files
  - `calls.py` — CALL/ENTER/EXIT/RUN/RELEASE/RESET/WAIT; `errors.py` — error table and exception types
- `tests/` — unittest-style tests run by pytest; `run_source(src, stdin_text=..., base_dir=...)` in `bbx_interpreter` is the usual harness (see `tests/test_calls.py` for multi-file programs).

## How the interpreter works (read before editing)
- Statements are flattened into one list; control flow is index jumps (`_jump`), not tree recursion. Blocks are linked by `_link_blocks`.
- Errors are `BBxError(code, detail)`. Trapping order: `END=` → `DOM=` → function-level `ERR=` → statement `ERR=` → `SETERR`; otherwise a `BBxRuntimeError` ends the run. `BranchTaken` abandons the rest of a statement after an ERR= branch inside an expression.
- Numbers are `Decimal`; `PRECISION n` means n decimal places, default 16. `%` variables are 32-bit integers.
- A program's task state is the list `TASK_ATTRS` in `calls.py`. **If you add per-program state to `Interpreter`, add it to `_reset_state` and to `TASK_ATTRS`**, or CALL/RUN will leak it.
- Inline `IF ... THEN a;b` runs through `_run_list` with the `_rest` stack so a GOSUB inside it resumes the rest of the line. `_install` keeps that list object; don't replace it mid-statement.
- Keyed files are a SQLite stand-in, not the BBx format. Channel 0 is the console.

## BASIS BBx background and version
**Target (decided by Phil, 2026-11-28): BBx PROGRESSION/4 compatibility.** This is the goal, but the code does not yet meet it. Everything built so far was checked against the current BASIS help pages, which describe PRO/5 and later (BBj). Those are newer than PROGRESSION/4. Known consequences:
- The PRO/5 rev 1.05 read.me (June 1997) says PRO/5 raised math precision from 14 to 16 digits, so the default `PRECISION 16` and the 16-digit statement in the docs do not describe PROGRESSION/4.
- Verbs and features read from current pages (SWITCH, WHILE/REPEAT, `DREAD`, `EXITTO`, `IOLIST`/`IOL=`, `%` integer variables, long names, `X[ALL]`, SQL, and so on) may not exist in PROGRESSION/4. Nobody has checked yet.
- Do not assume a feature is in scope because a current page documents it. A version audit (task still to be created and approved by Phil) must tag each feature as PROGRESSION/4, PRO/5 or BBj before more is built.
- Ask Phil which PROGRESSION/4 manual or page set is the reference; the online help may not cover it.

What the project is built from:
- The help site is documentation.basis.cloud (BASISHelp). It documents two runtimes side by side. Pages under `commands/` are the traditional **PRO/5** verbs (e.g. `commands/call_verb.htm`); BBj-specific variants sit under `commands/bbj-commands/` (e.g. `run_verb_bbj.htm`). Every page fetched so far was a `commands/` (PRO/5) page, apart from a failed look at the BBj RELEASE page. So the working target is PRO/5-style behaviour, with BBj-only features (classes, `BBjAPI()`, GUI, Java interop) out of scope.
- Pages read so far include: SWITCH, WHILE, REPEAT, ON, GOSUB, RESTORE, EXITTO, DEF/FNEND/FNERR, READ/INPUT/IOLIST, KEY functions, bitwise AND/IOR/XOR/NOT, Integer Variables and Arrays, Numeric Precision, Error Trapping Rules, CALL, ENTER, EXIT, RUN, RESET, WAIT. `GAPS.md` has the page-by-page verification table.
- Several PRO/5 pages were blocked by the fetch allowlist until found through WebSearch (RUN, RESET, WAIT worked that way); the RELEASE base page never loaded.

General background I know (from training, not verified against pages in this repo; confirm before relying on it):
- BBx is the Business BASIC dialect family from BASIS International. PRO/5 is the character-mode runtime; Visual PRO/5 added Windows GUI; BBj is the Java-based successor with objects and a GUI toolkit. Business BASIC descends from the MAI Basic Four dialect.
- Core traits: optional line numbers and labels, `;` as statement separator, `$` string and `%` integer suffixes, numbers with decimal-place `PRECISION`, numbered I/O channels (`OPEN (1)"file"`), option lists like `(1,KEY=k,ERR=label)`, `ERR`/`END`/`DOM` branches, `SETERR` and `RETRY`, mnemonics in single quotes (`'CS'`), `@(col,row)` cursor positioning, string templates (`DIM A$:IOLIST ...` style records), item lists/`IOLIST`, `MASK`/`STR()` formatting, `DEF FN` functions, `ENTER`/`CALL` for calling programs.
- File types: serial, keyed (`MKEYED`), direct, sort, string and program files, with multiple/segmented keys on keyed files. Here keyed files are a SQLite stand-in, not the real format.
- Error handling uses numbered errors (e.g. 0 to 255 for `EXIT n`, 127 as escape, 21 for a missing `CALL` label per the CALL page). Many numbers are not given on the pages, so this repo uses its own choices; they are listed in `EXTENSIONS.md`.

## Working method that has worked
1. Read the relevant BASIS page(s) first. WebFetch only works on URLs that appeared in a WebSearch result, so search for the page, then fetch the link. Some pages (RELEASE base page) were unreachable; record such gaps instead of guessing silently.
2. Change grammar, regenerate, implement, write tests, run the whole suite.
3. Update `EXTENSIONS.md`, `GAPS.md`, `README.md`; commit and push.
4. Use a task list for multi-step work and finish with a short summary of what changed and what is still open.

## Open work (see GAPS.md for detail)
- Not started: #7 multiple/duplicate/segmented keys; #16 cursor addressing (read `CURSOR.md`); #18 SETOPTS/OPTS and bare PRINT (known conflict with EXTENSIONS C22/C23); #20 channel options and file verbs (EXTRACT, FIND, LOCK, ERASE, RENAME, INPUTN); #22 missing functions (FILL, SWAP, PCK, UPK, SSORT, MASK, CVS, CRC, TIME, DATE, ENV, ARGV, PGM, INFO, KEYR, FID, FIN, IFF, CAST ...); #23 small behaviour gaps; #24 Rust port decision; #25 numeric edge cases.
- Not done in #21: `CONTINUE`, `CLEAR`, `BEGIN`, `START`, `SETESC`, `XCALL`, `LOAD`, console-mode `RUN`.
- Known open design choices: DEF FN parameters are local (kept deliberately); a failed verify raises error 45 instead of re-prompting; several error numbers (45, 41, 49, 20) are my own picks where the pages give none.
