# Extensions and deviations from BBx

This file lists everything in the interpreter that is **not** documented BBx/BBj behavior, so it is always clear what is real BBx and what is mine.

**Rule for maintainers:** any feature, syntax or behavior that is not in the BASIS documentation (documentation.basis.cloud) gets an entry here in the same change that adds it. When a step removes or replaces one, update its status below instead of deleting the row.

Last updated after the grammar-spellings change (GAPS.md step 2). Source of truth for "documented": the BASIS help pages checked on 2026-11-28.

Status values: **keep** (deliberate extension), **remove** (planned removal), **replace** (wrong behavior that will be changed to match the docs), **unverified** (might be correct; not confirmed).

## A. Deliberate extensions (not in BBx)

| # | Feature | What it does | Why it exists | Status |
|---|---|---|---|---|
| A1 | `:` as a statement separator | Removed: `:` after a print item now means an output mask (documented), so it cannot also separate statements | | removed |
| A2 | Bare `DEFAULT` | Same as the documented `CASE DEFAULT` inside `SWITCH` | Convenience; I originally wrote it this way | keep |
| A3 | `TRIM(s$)` | Strips leading and trailing spaces | Reading a `C(n)` template field returns the padded width | keep |
| A4 | `VAL(s$)` | Lenient string to number (empty string is 0) | I used it before finding that BBx uses `NUM()`; `NUM()` now exists | keep (extension; `NUM` is the documented one) |
| A5 | `NOT` and `XOR` operators | Logical not, exclusive or | The docs list only `AND` and `OR` (negation is `!`/`!()`) | removed in step 2 (`!` is the documented negation) |
| A6 | Keyed files stored in SQLite | `MKEYED` creates, `OPEN` opens a SQLite database (table `records(k, v)`, table `meta`); every write is committed at once; keys sort in binary order | Stand-in for BBx's binary keyed file format, which has no public layout | keep (never a BBx file; supersedes the JSON files of earlier versions, which now open as text) |
| A9 | `MKEYED fileid,keysize,records,recsize` only | Segmented `[field:offset:len]` key definitions, flags (D, N, U ...) are not supported; `records` and `recsize` are ignored; the key size limit is enforced | Documented form 1 is the only one that fits an SQLite stand-in | keep |
| A10 | `SERIAL` / `MKEYED` / `OPEN` ignore everything about the on-disk layout | A serial file is a plain UTF-8 text file; `PRINT (ch)` writes at the current position and `INPUT (ch)` reads lines | Real serial files are binary records | keep |
| A7 | `--tree` command-line flag | Prints the ANTLR parse tree | Debugging the grammar | keep |
| A8 | `run_source()` helper | Runs a program from a Python string | Used by the tests | keep |

## B. Invented behavior that differs from the docs (will be replaced)

| # | Feature | Mine | Documented | Planned in |
|---|---|---|---|---|
| B1 | `OPEN` `MODE=` | `"R"`, `"W"`, `"A"`, `"K"` choose how a file is opened | `MODE=` is a system-dependent option string (for example `"COPIES=7"`); an unsupported value gives error 152; files are created separately | **resolved in step 3** |
| B2 | `PAD(s,n,align,fill)` | align is 0, 1 or 2 | align is `"L"`, `"C"` or `"R"` | **resolved in step 3** |
| B3 | `RND(-n)` | seeds and returns 0 | seeds and returns a value from 0 up to (not including) 1 | **resolved in step 3** |
| B4 | `STR(n:mask)` | custom mask engine; 5 of 8 documented examples fail | `$` and `-` float against the first digit, `%` is a literal, `CR`/`DR`/`BDR` suffixes | **resolved in step 3** |
| B5 | `-2^2`, `2^3^2` | -4 and 512 | 4 and 64 (unary minus binds highest; all operators go left to right) | **resolved in step 2** |
| B6 | `AND` / `OR` precedence | `AND` binds tighter | same precedence, left to right | **resolved in step 2** |
| B7 | `PRECISION n` range | now 0 to 255, or -1 | 0 to 16, or -1 for floating point (BBj allows more) | **resolved in step 2** |
| B8 | Error numbers | 14, 15, 17, 20, 21, 40-42, 44-48 are my own | confirmed: 2, 11, 12, 26 (`NUM` mismatch), 43 (mask), 152 (unsupported `MODE`); `FNEND` reached is 24 | step 4 |
| B9 | Error messages | uncaught errors print as `!ERROR=n at line L (TEXT)`, the format shown on the NUM() page; only the text of error 26 (`STRING/NUMBER MISMATCH`) is taken from the docs, all other texts are mine | BBj messages differ; no official list was reachable | partly resolved in step 4 |

## C. Unverified (might be real BBx; not confirmed)

| # | Feature | Note |
|---|---|---|
| C1 | `PRINT` items separated by `,` that simply concatenate; trailing `,` suppresses the newline | The pages I found did not describe BBx PRINT separators |
| C2 | Template field type `N(w.d)` (decimals) | Docs show `N(3)`; decimal syntax not confirmed |
| C3 | ~~`AND` / `OR` as bitwise operators on integers~~ resolved: now logical (result 1 or 0, short-circuit, one precedence level) per the Numeric and Logical Operators page | resolved |
| C4 | `'CS'`, `'LF'`, `'CR'`, `'BEEP'` mnemonics and their output | Mnemonics exist in BBx; my escape-sequence mapping is a guess |
| C5 | `PAD` default alignment and truncation | Pending B2 |
| C6 | `TIM` and `DAY` values | `DAY` returns `mm/dd/yy`; `TIM` returns hours as a decimal; not checked |
| C7 | `INPUT` reading whole lines | Real BBx INPUT has field terminators and other options |
| C8 | Block `IF ... THEN` / `ELSE` / `ENDIF` and single-line `IF` with `ELSE` | Check against the IF verb page |
| C9 | `RESTORE` with a label, `ON n GOTO/GOSUB`, `RETRY`, `SETERR 0` | Not checked page by page |
| C10 | Sequential `READ (ch)` on a keyed file returns records in sorted key order | Real keyed-file behavior depends on the file type |
| C11 | `!expr` returns 1 when expr is 0, else 0; binds like unary minus | Docs say only that it "inverts the logical meaning" |
| C12 | Unary plus `+x` | Accepted; not confirmed in the docs |
| C13 | `PRECISION -1` (floating point) | Approximated with 16-digit decimals; real BBx prints binary floating point (E notation) |
| C14 | `PAD` default type L, default pad character space, truncation to `len`, a third argument that is not L/C/R used as the pad character | The page states none of this; the last rule is inferred from its `PAD("A",6,"_")` example |
| C15 | `STR` floating character when the page output looks shorter than the mask | The page prints `$3,352.30` for a 10-character mask; I keep the leading blank (the web page collapses spaces) |
| C16 | `#` after the decimal point | Always a digit here; the docs make it depend on SETOPTS byte 4 bit 4 |
| C17 | `.` in a mask when no digit is shown | Always printed when the mask has decimal places |
| C18 | Error 43 for string-mask mismatch, error 12 for creating an existing file, 45 for other wrong arguments | Numbers not given on the pages |
| C19 | `NUM` accepts only plain decimals (`+`/`-`, digits, one point) | The page defers to "numeric constant rules" and the SETOPTS OPTS value; hex and exponents not supported |
| C20 | `OPEN` detects a keyed file by the SQLite file header, and `MODE=""` is accepted as no option | Not in the docs; `MODE` with any text gives 152 |
| C21 | `RETURN` without `GOSUB` is error 47 (was 43, which the docs use for masks) | My own number |
| C22 | `PRINT` puts no space before an unformatted number | The WRITE page says it does; the PRINT page example (`?a` shows `50`) shows none. Not changed |
| C23 | `PRINT` with no list prints a linefeed | The WRITE page says an empty output list produces no linefeed. Not changed |
| C24 | `WRITE` ends every field with a linefeed, including the last | From the WRITE page; to a serial file this means one field per line |
| C25 | `FI` after an inline `IF` ends its scope; a standalone `FI` is the same as `ENDIF` | IF page; the page shows only the inline form |
| C26 | `@(col,row)` emits an ANSI cursor-move escape on a terminal and nothing otherwise; `@(col)` pads with spaces to that column | The WRITE page defines only the coordinates; the terminal behavior is mine |
| C27 | Mnemonics other than `'CS'`, `'LF'`, `'CR'`, `'BEEP'` produce no output; their parameters are evaluated and ignored | Device-specific per the Strings page |
| C28 | `INPUT` accepts leading prompt items (string, mnemonic, `@()`) before the variables, on the console only | READ page example `INPUT (0,ERR=1000)@(5,20),'CE',"ENTER NAME:"`; channel 0 as the console is not supported |
| C29 | String array elements created with `(len,fill)` are plain strings, not fixed-length | DIM page says elements are "initialized like a simple string" |
| C30 | Lexer allows 1-character mnemonic names and any length | Strings page says 2 to 16 |

## KEY functions (task #13)
- `KEY()`, `KEYF()`, `KEYL()`, `KEYN()`, `KEYP()` follow the KEY page. The file pointer is modelled as "the next record to read", so after `READ` of key k, `KEYP()` is k and `KEY()` is the key after it. The page does not say this directly; it is inferred from its `READ(1,KEY=A$)` / `KEYP()` example.
- `IND=` and `KNUM=` are accepted and ignored (the page calls `IND=` a utility option; `KNUM=` waits for multiple keys, task #7). A `WRITE` does not move the pointer.
- Function-level `END=label` needed a small grammar rule; `ERR=` is read from the argument text.

## DEF FN (task: DEF FN page check)
- `FNEND` reached at run time is error 24 (DEF page); the message text is mine.
- `FNERR n` raises error n at the calling expression (DEF page). Error numbers for wrong argument count (45) and type (26) are mine; the pages give none.
- **Extension (decided, not BBx):** parameters are local to each call and the caller's variables are left untouched. The DEF page says arguments are not dummy variables (`FNA(4)` leaves `Z=4`). Local parameters were kept on purpose so recursion works, and this is not planned to change.

## Flow control and DATA (second page pass)
- `READ A,B` with no channel still reads `DATA` items; the documented verb is `DREAD`, which is also accepted.
- `EXITTO` is only a branch here. The docs say it pops a level of the shared FOR/GOSUB/WHILE stack, but loops here have no such stack.
- `GOTO` out of `WHILE`/`REPEAT`/`FOR` is allowed. The docs say early exit must use `EXITTO`.
- `SWITCH` and `CASE` also accept string values. The docs only describe 32-bit integers.
- `CASE DEFAULT` matches when the scan reaches it, per the SWITCH page text I could read.

## Bitwise functions
- `AND()`, `IOR()`, `XOR()`, `NOT()` work on strings bit by bit, as the pages describe. Unequal lengths are my error 45 (the pages say "must be the same length" but give no number). They accept `ERR=` like other built-ins.
- Strings are Python text here, so each character is treated as one byte (code 0 to 255).
- `!()` is the same as the `!` operator (BBj documents `!` as the replacement; PRO/5 documents `!()`).

## Item lists and integer variables (task #19)
- A failed `LEN=min,max` or numeric-range verify is error 45, and a failed integer store is error 41. The pages give no numbers. Real BBx re-prompts on the console; this interpreter raises the error instead.
- `*` on output writes an empty field. The pages say only that it is a null field.
- Output items in a `READ` from a keyed file (text, mnemonics, `@()`) are ignored, since the READ page allows output during input only on terminals.
- `READ`/`INPUT` from channel 0 reads the console, and `PRINT (0)` writes it. Other channel-0 behaviour (TCB, terminal modes) is not modelled.
- A missing `IOL=` target is error 20 (the page says only "an error").
- `ALL`, `IOL` and `IOLIST` are now reserved words and cannot be variable names.

## PRECISION default
- The default is 16, as you asked. The Numeric Precision page names no default, only that 16 digits are guaranteed. `PRECISION n` keeps n decimal places, so `10/3` prints `3.3333333333333333` until a program sets a smaller value.

## Calling programs and control verbs (task #21)
Pages read: CALL, ENTER, EXIT, RUN, RESET, WAIT. The RELEASE base page was not reachable.
- `CALL "file::LABEL",args`: the label goes inside the string, as the RUN page example shows. `ERR=` is the only option. A missing label is error 21 (CALL page); a missing file is 12 (my number).
- By-reference arguments are copied in at `ENTER` and copied back when the called program returns, including after an error. Real BBx links the variables directly, so a callee that reads the caller's variable through a global would see no difference here only because variables are not shared. `X[ALL]` arrays are shared directly.
- `ENTER` mismatches: argument count is error 45 and type is error 26 (the page gives no numbers). A second `ENTER` is 49. `ENTER` with no list shares all variables and is error 45 if the caller passed arguments, 49 if the program already made data.
- An error in the called program that it does not trap leaves the call as that error, so the caller's `ERR=` sees the same number. `EXIT n` does the same with n (127 is escape).
- `EXIT` in a program that was not called just ends it. `ENTER` outside a `CALL` is only valid with no list.
- Saved and restored across a CALL: variables, ERR/SETERR/RETRY information, precision, GOSUB and FOR stacks, DATA pointer. Channels and the console are shared. Nesting is limited to 100.
- `RUN file` replaces the program, clears variables, RESET information and DATA, and keeps channels open. The RUN page says nothing about what is cleared, so this is my choice. A RUN inside a called program gives up the by-reference copy-back.
- `RELEASE` ends the whole run, callers included, and does not close anything beyond what the normal end of a run closes.
- `RESET` returns precision to this interpreter's default of 16, not the 2 the RESET page names, to match the PRECISION default above. It also clears the GOSUB and FOR state of the current level.
- `WAIT` accepts any non-negative number of seconds (the page says 0 to 255 and "some systems" allow longer).
- `CONTINUE`, `CLEAR`, `BEGIN`, `START`, `SETESC`, `XCALL`, `LOAD` and console-mode `RUN` are not done.

## BBj features accepted beyond the PRO/5 target
Two BBj pages ([differences](https://documentation.basis.cloud/BASISHelp/WebHelp/usr/BBj_Enhancements/bbj_bbx_differences.htm), [language changes](https://documentation.basis.cloud/BASISHelp/WebHelp/usr/BBj_Enhancements/miscellaneous_language_changes_for_bbj.htm)) list these as new in BBj, so they are extensions relative to PRO/5, not PRO/5 behaviour:
- Programs without line numbers (PRO/5 programs are numbered; labels are accepted either way).
- Multi-line `IF ... THEN` / `ELSE` / `ENDIF` blocks. PRO/5 has the one-line `IF` with `ELSE` and `FI`.
- PRO/5 limits not enforced here: numeric range ±1E±64, 32-character identifier length.

## Functions added in task #22
- `PCK` byte layout is mine: the page gives only the size, the 4-byte example, the discarded left digits, and that -2 compares above -1. A positive number is plain packed decimal (2 digits a byte); a negative number is an `F` nibble followed by 2*size-1 digits. Data packed by real PRO/5 will not unpack here. `UPK` of anything else is error 45.
- `SWAP` with no second argument swaps as for option 7 on a little-endian host and does nothing on a big-endian host; the page says only "according to the architecture of the host".
- `FILL` with a negative length or an empty string is error 45 (the page is silent).
- `CRC` treats the 2-byte seed and result as big-endian; the page does not say which byte is which. The result matches CRC-16/ARC, so `CRC("123456789")` is `$BB3D$`.
- `CVS` code 64 changes nothing, because `SETOPTS`/`OPTS` are not implemented. Nonprintable means a code below 32 or 127.
- `SSORT` supports only `SSORT(str,recsize)`; the key-descriptor form (needs `KGEN`) is error 45. A string whose length is not a multiple of the record size is error 45.
- `ARGV(0)` is the path of the interpreter script, not a PRO/5 executable. User arguments follow a lone `-` on the command line: `python bbx_interpreter.py prog.bbx - 1 "My Company"` gives `ARGC` 3. `ARGC` is a new variable name.
- `JUL` and `DATE` use standard Julian day numbers at midnight (1970-01-01 is 2440588). The PRO/5 pages say only "days since January 1, 4713 BC"; the anchor 1721426 = January 1, 1 AD comes from the SQL JUL page. The BBj pages give no epoch either. Dates use the proleptic Gregorian calendar throughout (the page says dates before 1752 follow historical calendars).
- `JUL` with a year below 100 reads 19xx (00 is 1900), as the page says, so year 1 AD can only be reached through `DATE(1721426)`. A bad date, or `DATE` of a number below 1721426, is error 41 (the SQL page names `!ERROR=41` for the range). `DATE` with a time of 24 or more hours is error 45.
- `DATE` names are English and the default mask is `%Mz/%Dz/%Yz`, because `STBL("!DATE")` and `STBL("!LOCALE")` are not implemented. The BBj-only indicators (`%t %P %a %J %W %w %d %y`) and the `MODE=` option are not accepted. A function-level `ERR=` is not accepted inside `DATE(n:format)`; use `SETERR` or a statement `ERR=`.
- The grammar now lets `DATE(julian,time:format)` carry a comma before the colon; `STR` still takes exactly one value.
- A called program starts with the caller's current `PRECISION`: the CALL page lists precision as saved and restored but does not list it among the things reset on entry. (An earlier version reset it to 16 on every CALL; found while building the microerp sample.) `RUN` still starts at the default.

## Compiled programs (.bbc), task #34
Not BBx: BBx has its own tokenised program format; this one is mine. `--compile prog.bbx [out.bbc]` saves the compiled IR tree (a pickle behind the magic line `BBXIR1`); running a `.bbc` file, or `CALL`/`RUN` on one, skips parsing. Loading only rebuilds `bbxpy.ir` classes, so a crafted file cannot run code; a damaged or foreign file is a syntax error (error 45 inside CALL/RUN). The format is not stable across grammar changes: recompile after upgrading. `ir_schema.py` is generated by `tools/gen_ir_schema.py`.
