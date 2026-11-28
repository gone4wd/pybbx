# BBx-style BASIC interpreter (ANTLR + Python)

A Business-BASIC interpreter modelled on BASIS BBx. Source is parsed by an
ANTLR grammar (`grammar/BBxLexer.g4`, `grammar/BBxParser.g4`); `bbx_interpreter.py` (entry point) with the `bbxpy` package
walks the parse tree with a `BBxParserVisitor` subclass.

**This is BBx-inspired, not a verified BBx/BBj clone.** Parts were checked against the BASIS help pages (see the verification table at the end); the rest is my own choice. Everything that is not documented BBx behavior is listed in EXTENSIONS.md, and no real BBx runtime or file format is involved.

## Run

    pip install -r requirements.txt
    python bbx_interpreter.py examples/hello.bbx
    python bbx_interpreter.py --tree examples/hello.bbx   # print the ANTLR parse tree
    python bbx_interpreter.py --compile prog.bbx out.bbc  # compile once
    python bbx_interpreter.py out.bbc                     # run compiled (needs no antlr4)
    python -m unittest discover -s tests                  # 79 tests

The generated parser (`bbxgen/`) is checked in, so Java is not needed to run it.
To regenerate after editing a grammar, see `build_parser.sh`. The checked-in
files were produced with **antlr-ng** (a Node port of the ANTLR tool) because the
ANTLR jar could not be downloaded in my environment; the same grammars should
also work with the standard Java tool, but I have not run them through it.

## Supported

| Area | Features |
|---|---|
| Program form | optional line numbers, labels (`NAME:`), `;` statement separator (`:` is not a separator; after a print item it introduces a mask, `PRINT X:"##0.00"`), `\` line continuation, `REM`, case-insensitive keywords |
| Data | decimal numbers with `PRECISION n` (default 16, set by you; it is the number of decimal places kept), strings, `%` integer vars, arrays `DIM A[10]`, `M[3,4]`, `S$[5]` (indexes 0..n), fixed-length strings `DIM A$(20)`, substrings `A$(2,3)` for read and assignment |
| Control | `IF..THEN..ELSE` (single line), `IF..THEN`/`ELSE`/`ENDIF` blocks, `FOR/NEXT/STEP`, `WHILE/WEND`, `REPEAT/UNTIL`, `SWITCH/CASE/CASE DEFAULT/BREAK/SWEND` (falls through without BREAK; bare `DEFAULT` accepted as an extension), `GOTO`, `GOSUB/RETURN`, `ON n GOTO/GOSUB`, `END`, `STOP`, `CALL`/`ENTER`/`EXIT`, `RUN`, `RELEASE`, `RESET`, `WAIT` |
| Functions | `DEF FNx(a,b)=expr` and multi-line `DEF FNx(..)` ... `RETURN v` ... `FNEND` (recursion works) |
| Builtins | LEN STR NUM VAL* CHR TRIM* ASC UCS LCS PAD SUB POS HTA ATH BIN DEC INT IPT FPT ABS SGN SQR SIN COS TAN ATN LOG EXP RND ROUND MIN MAX MOD TAB ERRMES, plus `TIM`, `DAY`, `ERR` (*`TRIM` and `VAL` are extensions, not BBx functions) |
| Formatting | `STR(n:mask)` numeric masks and `STR(s$:mask)` string masks per the BASIS pages (error 43 when a value does not fit), `'CS' 'LF' 'CR' 'BEEP'` mnemonics |
| String templates | `DIM R$:"NAME:C(14),BAL:N(10.2)"` or `DIM R$:T$` with the template in a variable; fields `R.NAME$` (character) and `R.BAL` (numeric) for read and assignment, including `INPUT`/`READ` targets; `READ RECORD` / `WRITE RECORD` move the whole record string to or from keyed and text files |
| I/O | `PRINT` and `WRITE` (`?` is `PRINT`; `WRITE` ends every field with a linefeed, `PRINT` ends the list with one; items may carry a mask, `num:mask` or `string:mask`), `PRINT RECORD`/`WRITE RECORD`, `INPUT`, `READ/DATA/RESTORE`; files created with `SERIAL "name"` or `MKEYED "name",keysize,records,recsize`, then `OPEN (ch)"name"`, `PRINT (ch)`, `INPUT (ch)`, `READ/WRITE/REMOVE (ch,KEY=k)`, `CLOSE (ch)`; option branches `END=` (error 2), `DOM=` (error 11), `ERR=` (anything else), checked in that order |
| Errors | `SETERR label`, `SETERR 0`, `RETRY`, `ERR`, `ERRMES(n)` |

**What is not real BBx:** see [EXTENSIONS.md](EXTENSIONS.md) for the full list of extensions, invented behavior and unverified items. It is updated with every change.

## Changes after checking the BASIS documentation (step 1)

Checked against documentation.basis.cloud (PRINT, SWITCH, Error Trapping Rules, String Templates pages):

* `;` now separates statements, as in the SWITCH and DEF examples. **`PRINT A;B` no longer works**: items are separated by `,`, and a trailing `,` suppresses the newline. The documentation I found did not describe BBx PRINT separators, so that part is still a guess.
* `INPUT "prompt",A$` takes a comma only.
* `CASE DEFAULT` is the documented form; bare `DEFAULT` is kept as an extension.
* `WRITE` is the same verb as `PRINT`. On a keyed channel the items are stored as one record under `KEY=`.
* `PRINT RECORD (ch,KEY=k) A$` is accepted (same as `WRITE RECORD`).
* `DOM=` added, with the documented trapping order END, DOM, ERR.

Still open (step 4): test-by-test page citations for the older tests, error numbers and messages I invented, and the unverified items in EXTENSIONS.md. Steps 2 and 3 aligned operators, `PRECISION`, `PAD`, `NUM`, `RND`, `STR` masks and the file verbs with the BASIS pages.

## Differences and choices (check these against real BBx)

* **String templates:** the template can be any string expression (`DIM R$:T$`), but `IOL=` is not supported. Only `C(n)` (character) and `N(w)` / `N(w.d)` (numeric, stored as right-justified text) field types exist; no binary or other BBx field types. A character field read returns the full padded width (use `TRIM`). A value too long for a character field is truncated; a number too wide for a numeric field is an error. `N(w.d)` rounds to `d` decimals on write. This syntax and these semantics are from my recollection of BBx, not checked.
* **Keyed files are SQLite databases**, not BBx's binary format (no public layout exists). Any SQLite tool can read them (`records` table). `MKEYED` creates it; `OPEN` of a missing file is error 12 and any `MODE=` text is error 152. Sequential `READ (ch)` returns records in sorted key order, continuing after the last key read.
* **Modes:** `R` (default, text read), `W`, `A`, `K`. Real BBx has a different option set.
* **Error numbers:** 2 (end of file), 11 (record not found) and 12 (file missing) are my best recollection of BBx's; the rest (20, 21, 26, 40-47 ...) are this project's own. Messages are mine.
* `PAD(s,len[,"L"|"C"|"R"[,padchr]])` as on the BASIS PAD page. Defaults, truncation and a non-L/C/R third argument being the pad character are inferred (EXTENSIONS.md C5).
* `RND(n)` returns an integer 0..n-1 for n > 0; `RND(0)` returns a fraction; `RND(-n)` seeds with n and returns a fraction.
* `PRINT` items are separated by `,` and simply concatenate; a trailing `,` suppresses the newline. There are no print zones. (Unverified.)
* `AND`/`OR` are logical (result 1 or 0, short-circuit) and share one precedence level, per the Numeric and Logical Operators page. Bitwise work is done by the `AND()`, `IOR()`, `XOR()`, `NOT()` string functions. Comparisons give 1 or 0.
* `DEF FN` functions are registered when the program loads. Only parameters are local to each call (an extension: the DEF page says arguments are not dummy variables); all other variables are global.
* `PRINT (1)-5` is read as an expression, not a channel (the ambiguity resolves in favour of the expression).
* In a single-line `IF ... THEN a; GOSUB x; b`, statements after a `GOSUB` inside the same THEN branch are skipped on return.
* Block statements (`FOR`, `IF` block, `WHILE`, ...) are not allowed inside a single-line `IF`; this is reported as a syntax error.

## Not implemented

`EXTRACT`/`SELECT`, template field types other than C and N, `CVT`, `MSGBOX`, `ESCAPE`/`SETESC`, `ERASE`, `FILE`, binary file formats, and all BBj features (classes, objects, `BBjAPI()`, GUI, Java interop).

## Layout

    grammar/BBxLexer.g4, BBxParser.g4   the ANTLR grammars
    bbxgen/                             generated lexer, parser, visitor (build_parser.sh)
    bbx_interpreter.py                  command-line entry point (also `python -m bbxpy`)
    bbxpy/                              the interpreter, one concern per module:
      interpreter.py                      Interpreter class (state setup; combines the mixins)
      compiler.py                         source to IR tree (the only ANTLR user)
      ir.py, ir_schema.py                 IR node classes (generated schema), dump/load of .bbc
      loader.py                           flatten the IR to statements, link blocks
      runtime.py                          run loop, variables, type coercion, PRECISION
      expressions.py, templates.py        expression evaluation; string template fields
      builtins.py                         built-in functions (LEN, PAD, NUM, RND, ...)
      control.py                          IF, FOR, WHILE, SWITCH, GOSUB, DEF FN, END
      statements.py                       assignment, PRINT, INPUT, DIM, DATA/READ, SETERR
      fileio.py, files.py                 OPEN/SERIAL/MKEYED/READ/WRITE; SQLite keyed store, channels
      output.py, masks.py                 console/channel output; STR() masks
      values.py, program.py, errors.py    value types, statement/frame types, error table
      cli.py                              run_source() and main()
    EXTENSIONS.md                       everything that is not documented BBx behavior
    examples/*.bbx                      sample programs (ledger.bbx shows templates)
    tests/                              unit tests (test_bbx, test_templates, test_step1..3)


## Verification status against the BASIS documentation

"Page" means the behavior was checked against that BASIS help page and a test cites it (tests/test_step1.py to test_step3.py). "Partly" means some details are inferred (see EXTENSIONS.md). "Mine" means no page was found or checked.

| Area | Status | Where |
|---|---|---|
| Operator precedence, `AND`/`OR`, `!`, `PRECISION` range | Page (`!` return values: partly) | test_step2 |
| `PRINT RECORD`, `;` separator, `SWITCH`/`CASE DEFAULT` | Page | test_step1 |
| Hex strings, exponents, `DIM` bounds and fill, `@()`, mnemonic parameters, `A(i)` arrays | Page | test_step6 |
| `FOR`/`NEXT` always runs once, `WRITE` linefeed per field, `num:mask` output items, `FI`, `""` quote escape, `?` | Page (`PRINT` leading space and empty `PRINT`: conflicting pages, not done) | test_step5 |
| `DIM A$:B$` string templates | Page | test_step1, test_templates |
| `END=`/`DOM=`/`ERR=` order, errors 2, 11, 12 | Page | test_step1 |
| `STR` numeric and string masks | Page (floating character width: partly) | test_step3 |
| `PAD`, `NUM`, `RND` | Page (`PAD` defaults: partly) | test_step3 |
| `SERIAL`, `MKEYED`, `OPEN`, `MODE` (error 152) | Page for syntax; file format is a stand-in | test_step3 |
| `IF`/`ELSE`/`ENDIF`, `FOR`/`WHILE`/`REPEAT`, `GOSUB`, `ON`, `DEF FN`, arrays, substrings, `READ`/`DATA` | Mine (not checked page by page) | test_bbx |
| `PRINT` comma semantics, `TIM`, `DAY`, `INPUT` lines, mnemonics | Mine | test_bbx |
| Error numbers other than 2, 11, 12, 24, 26, 43, 152 and all error texts except 26 | Mine | EXTENSIONS.md B8, B9 |
