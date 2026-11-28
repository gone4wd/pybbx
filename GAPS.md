# Gaps between this interpreter and the BASIS documentation

Compared on 2026-11-28 against the BASIS help pages (documentation.basis.cloud), **scoped to PRO/5 in character mode** (decided 2026-11-28; see section 0). This file lists what is **missing**, what **differs**, and what was **not checked**. EXTENSIONS.md is the other direction: things this interpreter has that BBx does not.

How to read it: "Doc" is what the page says. "Code" is what bbxpy does today. Severity is my judgment: **H** changes the results of ordinary programs, **M** breaks less common programs, **L** rarely matters.

Pages used: [Verbs list](https://documentation.basis.cloud/BASISHelp/WebHelp/commands/Alphabetical_Verbs.htm), [Functions list](https://documentation.basis.cloud/BASISHelp/WebHelp/commands/Alphabetical_Functions.htm), [IF](https://documentation.basis.cloud/BASISHelp/WebHelp/commands/if_verb.htm), [IF (BBj)](https://documentation.basis.cloud/BASISHelp/WebHelp/commands/bbj-commands/if_then_else_statements_bbj.htm), [FOR/NEXT](https://documentation.basis.cloud/BASISHelp/WebHelp/commands/for_next_verbs.htm), [WRITE](https://documentation.basis.cloud/BASISHelp/WebHelp/commands/write_verb.htm), [PRINT](https://documentation.basis.cloud/BASISHelp/WebHelp/commands/print_verb.htm), [READ](https://documentation.basis.cloud/BASISHelp/WebHelp/commands/read_verb.htm), [DIM](https://documentation.basis.cloud/BASISHelp/WebHelp/commands/dim_verb.htm), [TIM](https://documentation.basis.cloud/BASISHelp/WebHelp/commands/variables/tim_variable.htm), [Strings](https://documentation.basis.cloud/BASISHelp/WebHelp/usr/Language_Concepts/strings.htm), [Substrings](https://documentation.basis.cloud/BASISHelp/WebHelp/usr/Language_Concepts/substrings.htm), [Numeric constants, variables and arrays](https://documentation.basis.cloud/BASISHelp/WebHelp/usr/Language_Concepts/numeric_constants_variables_and_arrays.htm), [Numeric precision and range](https://documentation.basis.cloud/BASISHelp/WebHelp/usr/Language_Concepts/numeric_precision_and_range.htm), [Error trapping rules](https://documentation.basis.cloud/BASISHelp/WebHelp/usr/Language_Concepts/error_trapping_rules.htm). Pages from steps 1 to 3 (STR, PAD, NUM, RND, SERIAL, MKEYED, Numeric Output, operators) are already covered in README.md and EXTENSIONS.md.

The doc was read through a page summarizer, so a detail the summary left out may exist on the page. Items marked "page silent" mean the summary said so; they are worth a second look at the page itself.

## 0. Scope: PRO/5 character mode

Target: PRO/5. Out of scope: Visual PRO/5 (GUI) and BBj. PROGRESSION/4 was the first choice, but no documentation for it is available.

**How reliable the tags are.** The Verbs and Functions list pages carry no product markers. Their "BBj-Specific Description" column means a BBj variant page exists, not that the verb is BBj-only, and the page summarizer treated it both ways. The only firm PRO/5-versus-BBj facts come from two pages: [BBj Changes from Earlier Versions of BASIS Products](https://documentation.basis.cloud/BASISHelp/WebHelp/usr/BBj_Enhancements/bbj_bbx_differences.htm) and [Miscellaneous Language Changes for BBj](https://documentation.basis.cloud/BASISHelp/WebHelp/usr/BBj_Enhancements/miscellaneous_language_changes_for_bbj.htm). Tags below marked **page** come from those; **list** means inferred from the list page and needs a check on the individual page before work starts.

### 0.1 BBj features this interpreter accepts (not PRO/5)

| Feature | Tag | Status here |
|---|---|---|
| Optional line numbers (PRO/5 programs are numbered) | page | Accepted; EXTENSIONS |
| Multi-line `IF..THEN..ELSE..ENDIF` | page | Accepted; EXTENSIONS. The one-line `IF` with `FI` is the PRO/5 form |
| Substrings on any string expression, e.g. `FID(1)(1,1)` | page | Substring read on variables only today; the call form is not checked |
| Unlimited dimensions (`DIMS()`) | page | Not accepted: three dimensions maximum, which matches PRO/5 |
| `[]` as `[ALL]`; numeric array init `DIM A[10](1)` | page | Not accepted (correct for PRO/5) |
| `PRECISION n,x` second argument | page | Not accepted (correct for PRO/5) |
| `REM` must be followed by a space | page | Lexer accepts `REM` alone; either way is fine for PRO/5 |
| `ENV()`, `MASK()` (Perl-style), `DIMS()`, `TCB(14)`, template types `A` and `O`, `XKEYED`, `VKEYED` | page | Not implemented; leave out |

### 0.2 PRO/5 limits this interpreter does not enforce

| Limit (PRO/5 per page) | Status here | Sev |
|---|---|---|
| Numeric range ±1E±64 with 16 digits | Decimal has no range limit, so overflow never errors | M |
| Program identifiers and user-function names up to 32 characters | Any length | L |
| Three dimensions maximum | Enforced | ok |
| User-defined attribute strings up to 255 bytes; string mnemonic arguments up to 250 bytes | Not enforced | L |
| Field types `I` and `U` are 6 bytes (BBj: 8) | Template types other than `C` and `N` are not implemented | M |

### 0.3 Out of scope (do not build)

| Group | Items | Basis |
|---|---|---|
| Visual PRO/5 GUI | window, control, menu, resource and clipboard verbs and functions: `WININFO()`, `MENUINFO()`, `RES*()`, `CLIP*()`, `CLIPCLEAR`, `CLIPFROMFILE`, `CLIPFROMSTR`, `CLIPLOCK`, `CLIPTOFILE`, `CLIPUNLOCK`, `RESCLOSE`, `SENDMSG()`, `MSGBOX()`, `NOTICE()`, `PROMPT()` | GUI by name |
| BBj objects | `CLASS`, `CLASSEND`, `METHOD`, `METHODEND`, `INTERFACE`, `INTERFACEEND`, `DECLARE`, `USE`, `THROW`, `CALLBACK`, `REMOVE_CALLBACK`, `PROCESS_EVENTS`, `DENUM`, `FULLTEXT`, `PUB()`, `SCALL()` | list |
| BBj file and data verbs | `XKEYED`, `VKEYED`, `JKEYED`, `JOPEN`, `JERASE`, `XFILE`, `REDIM`, `SETTERM`, `TCLOSE`, `TCOMMIT`, `TROLLBACK`, `SQLCOMMIT`, `SQLROLLBACK` | list; check each page first, since transactions and `SETTERM` may exist in PRO/5 |
| Unclear | `SAVEP`, `SCAN`, `CLEARP` (they edit programs, so low value anyway) | list |
| Removed in BBj, so only PRO/5 has them | `CISAM`, plotter devices, `CLIPLOCK` | page |

## 1. Behavior that differs from the docs

| # | Area | Doc | Code | Sev |
|---|---|---|---|---|
| 1 | `FOR`/`NEXT` | The test happens at `NEXT`, so the body always runs at least once | **Fixed.** The test is at `NEXT` | done |
| 2 | `PRINT` vs `WRITE` | `WRITE` ends every field with a linefeed. `PRINT` ends the list with one linefeed unless the list ends in a comma, and puts a space before an unformatted number. (The PRINT page also says the two are identical, which the WRITE page contradicts.) | **Partly fixed.** `WRITE` now ends every field with a linefeed. The leading space before a `PRINT`ed number is not added because the PRINT page's own example shows none (EXTENSIONS C22), and an empty `PRINT` still prints a linefeed (C23) | partly |
| 3 | `AND` / `OR` | Logical operators: result 1 or 0, short-circuit, one precedence level; bitwise work is done by the functions `AND()`, `IOR()`, `XOR()`, `NOT()` | **Fixed.** Operators are logical; the four functions added | done |
| 4 | Error trapping order | END=, DOM=, then a function-level `ERR=`, then a statement-level `ERR=`, then `SETERR` | **Fixed.** Same order; built-ins accept `ERR=` and `END=` (tests/test_errors.py) | done |
| 5 | `SETERR` / `RETRY` | Taking an error branch saves the current `SETERR` and resets it to zero; `RETRY` restores it; errors and retries do not nest | **Fixed.** Saved, reset and restored | done |
| 6 | Untrapped errors | Console mode prints the error number and the offending line | Prints `!ERROR=n at line L (text)` and exits (the number format follows the NUM page) | L |
| 7 | Substring range errors | A reference outside the string is error 47; `A$(0,0)` is allowed and gives a null string; `start` may be N+1 only when `length` is 0 | **Fixed.** Error 47 for out-of-range references | done |
| 8 | Array subscript errors | An out-of-range or wrong-count subscript is an error (number not on the page) | My error 41 | L |
| 9 | Variable names | A letter followed by up to 31 letters, digits or underscores; may not start with `FN`. PRO/5 limits names to 32 characters (BBj: unlimited) | Any length; the `FN` prefix rule is not enforced | L |
| 10 | Unassigned variables | Numbers are 0 and strings are null, and SETOPTS can change this | Same defaults; SETOPTS not implemented | L |
| 11 | `TIM` | Fractional hours (`14.50`) | Fractional hours, rounded to `PRECISION`. Matches | ok |
| 12 | `DIM A$(n)` | The page says `DIM A$(5,"*")` equals `LET A$="*****"`, and `DIM` does not make a simple string fixed-length | `DIM A$(n)` makes a fixed-length string (my design); the fill argument is not accepted | M |
| 13 | `IF` | One-line form with `ELSE` and a closing `FI`/`ENDIF`; "ELSE pairs with the most recent THEN that has no ELSE"; the multi-line block form is a BBj feature (section 0.1) | Block `IF` works (a BBj feature, kept as an extension); **`FI` is now accepted**; nested one-line pairing is untested | partly |
| 15 | `DEF FN` | Executing `FNEND` is error 24; `FNERR n` raises error n at the call; arguments are not dummy variables (the page's example says `FNA(4)` assigns 4 to `Z`) | **Mostly fixed.** Error 24 and `FNERR` done, argument count/type errors (45/26) are my numbers. **Kept as an extension (decided):** parameters are local to each call, which keeps recursion working but differs from the page (EXTENSIONS.md). Not enforced: DEF must start a line without a label, the multi-line restrictions (no `OPEN`, `CLOSE`, `CALL`...), `FNA%` names being unsupported | M |
| 14 | `PRECISION` default | The page states no default and guarantees 16 digits | **Default 16** (your decision; the page states no default) | done |

## 2. Syntax the grammar does not accept

| # | Feature | Doc | Sev |
|---|---|---|---|
| 1 | ~~`FI` as a synonym for `ENDIF`~~ **done** | IF page | done |
| 2 | ~~`?` as an alias for `PRINT`~~ **done** | PRINT page | done |
| 3 | ~~`""` inside a string for a literal quote~~ **done** | Strings page | done |
| 4 | ~~Hex string constants `$50524F2F35$` and `$$`~~ **done** | Strings page | done |
| 5 | ~~Mnemonics with parameters, such as `'BOX'(10,12,4,4)` or `'FONT'("pica")`, and names of 2 to 16 characters with digits and underscores~~ **done** | WRITE page | done |
| 6 | ~~`@(x,y)` and `@(x)` cursor positioning in output and input lists~~ **done** | WRITE and INPUT pages | done |
| 7 | ~~Numeric constants with exponents (`3.14E-2`) and a leading `+`/`-` or `.`~~ **done** | Numeric constants page | done |
| 8 | ~~Array bounds `DIM B[-5:20,100]`, at most three dimensions, string arrays `DIM A$[10:20](10,"*")`~~ **done** | DIM page; mine takes only upper bounds and does not limit dimensions | done |
| 9 | ~~`DIM` fill argument: `DIM A$(9,"A")`~~ **done** | DIM page | done |
| 10 | ~~Output items with masks: `PRINT X:"$##,###.00"` and `string:mask`~~ **done** (this made `:` a mask introducer, so `:` no longer separates statements) | WRITE page | done |
| 11 | ~~`array[ALL]` and `*` (null field) as output or input items~~ **done** | WRITE and READ pages | done |
| 12 | ~~`IOLIST` and `IOL=`~~ **done** (nesting, input/output split) | READ, WRITE and IOLIST pages | done |
| 13 | Channel options other than ERR/END/DOM/KEY/MODE: `KNUM=`, `IND=`, `DIR=`, `TIM=`, `SIZ=`, `LEN=`, `TBL=` | READ and WRITE pages | M |
| 14 | ~~`INPUT` with `@()`/mnemonics in the list and verify options (`N$:("FRED"=2100)`, `LEN=a,b`, numeric range)~~ **done**; channel 0 is the console. Failed verify is an error (45), not a re-prompt | READ page | done |
| 15 | ~~Integer variables~~ **done**: storing a non-integer or a value outside 32 bits is error 41 (number is my choice) | Integer Variables page | done |
| 16 | ~~Parentheses instead of brackets for arrays (`A(1)`), which PRO/5 converts~~ **done** | Numeric constants page | done |

## 3. Verbs on the documentation list that are not implemented

Implemented: `CALL`, `ENTER`, `EXIT`, `RUN`, `RELEASE`, `RESET`, `WAIT`, `LET`, `PRINT`, `DREAD`, `EXITTO`, `IOLIST`, `WRITE`, `INPUT`, `IF`, `FOR`/`NEXT`, `WHILE`/`WEND`, `REPEAT`/`UNTIL`, `SWITCH`/`CASE`/`SWEND`, `BREAK`, `GOTO`, `GOSUB`, `RETURN`, `ON`, `DIM`, `READ`, `DATA`/`RESTORE` (checked only by my own tests), `OPEN`, `CLOSE`, `REMOVE`, `SETERR`, `RETRY`, `PRECISION`, `DEF`/`FNEND`, `END`, `STOP`, `SERIAL`, `MKEYED`.

Missing, grouped by what they would take:

| Group | Verbs |
|---|---|
| Control flow | `CONTINUE`, `CLEAR`, `BEGIN`, `START`, `SETESC`/`ESCAPE` (`EXIT`, `RELEASE`, `RESET`, `WAIT` done in task #21; `EXITTO` is a plain branch) |
| Calling programs | `XCALL`, `LOAD`, `MERGE`, `PROGRAM`, `EXECUTE`, `START` (`CALL`, `ENTER`, `RUN` done in task #21; `RUN` without a name is console-only) |
| Data | `CLEAR`, `STRING`, `FIELD`, `FLOATINGPOINT`, `SETOPTS` (`IOLIST` done) |
| Files (in scope) | `EXTRACT`, `FIND`, `INPUTE`, `INPUTN`, `LOCK`, `UNLOCK`, `FILE`, `FILEOPT`, `CHANOPT`, `INITFILE`, `INDEXED`, `DIRECT`, `SORT`, `CISAM`, `ERASE`, `RENAME`, `CHDIR`, `MKDIR`, `RMDIR`, `PREFIX`, `SETDRIVE`, `TABLE`, `SELECT` (`XKEYED`, `VKEYED`, `JKEYED`, `JOPEN`, `JERASE`, `XFILE` out of scope) |
| Errors and tracing | `ESCAPE`, `ESCON`/`ESCOFF`, `SETESC`, `SETTRACE`, `ENDTRACE`, `DUMP` |
| Time and system | `SETDAY`, `SETTIME`, `SETTERM`, `RESERVE`, `DISABLE`, `ENABLE`, `BACKGROUND`, `BEGIN` |
| SQL | `SQLOPEN`, `SQLCLOSE`, `SQLEXEC`, `SQLPREP`, `SQLSET` in scope (the 1.05 read.me lists SQL access); `SQLCOMMIT`, `SQLROLLBACK` out of scope. Large; needs a decision |
| Transactions | `TCLOSE`, `TCOMMIT`, `TROLLBACK`: unclear whether PRO/5 has them (the 1.05 read.me mentions transaction tracking); check pages first |
| Clipboard and resources | out of scope (section 0.3), except `ADDR`, `LCHECKIN`, `UPDATELIC`, which are licensing and low value |
| Program editing (not meaningful for a script runner) | `AUTO`, `EDIT`, `LIST`, `RENUM`, `SAVE`, `SAVEP`, `SCAN`, `CLEARP`, `DROP`, `DELETE` |
| BBj object features | out of scope (section 0.3) |

`REM` is handled by the lexer; its details were not compared.

## 4. Functions on the documentation list that are not implemented

Implemented: `ABS`, `ARGV` (and `ARGC`), `ASC`, `ATH`, `ATN`, `BIN`, `CHR`, `COS`, `CRC`, `DATE` (no `STBL`, so English names and the default `%Mz/%Dz/%Yz`), `CVS` (code 64 does nothing until `SETOPTS`), `DEC`, `ERRMES`, `FILL`, `FPT`, `HTA`, `INT`, `JUL`, `LEN`, `LOG`, `MAX`, `MIN`, `MOD`, `NUM`, `PAD`, `PCK`, `POS`, `RND`, `ROUND`, `SGN`, `SIN`, `SQR`, `SSORT` (record-size form only), `STR`, `SWAP`, `UPK`, plus `ERR`, `TIM`, `DAY` as variables.

Not on the fetched function list, so unchecked and possibly mine only: `UCS`, `LCS`, `SUB`, `IPT`, `TAN`, `EXP`, `TAB`. (The list page may be incomplete.) `TRIM` and `VAL` are known extensions.

Missing:

| Group | Functions |
|---|---|
| Logic on strings | ~~`AND()`, `IOR()`, `XOR()`, `NOT()`~~ done; `!()` works as the `!` operator |
| Keys and files (`KEY`, `KEYF`, `KEYL`, `KEYN`, `KEYP` done) | `KEYR()`, `KGEN()`, `FID()`, `FIN()`, `IND()`, `FILEOPT()`, `FILEOPEN()`, `FILESAVE()`, `DSK()`, `DIR()`, `TBL()`, `TMPL()`, `LINFO()`. `XFID()`, `XFIN()`, `XKGEN()`, `XSSORT()` follow `XKEYED` and are out of scope |
| Strings | `LST()`, `NULL()`, `CPL()`, `CVT()`, `LEVENSHTEIN()`, `ADJN()`, `FIELD()`, `NFIELD()`, `HSH()`, `HSA()`, `CRC16()`, `LRC()`, `ENCRYPT()`, `DECRYPT()` |
| Time | `TIME()` (only a BBj page found), `GAP()` (unchecked) |
| System | `ARGV()`, `PGM()`, `INFO()`, `STBL()`, `SERVERENV()`, `CLIENTENV()`, `TCB()`, `TSK()`, `SSZ()`, `BSZ()`, `EPT()` |
| Other | `IFF()`, `FNx()` (my `FN` names differ), `NEVAL()`, `SEVAL()`, `CAST()`, `FBIN()`, `FDEC()`, `CTRL()`, `SQLERR()`, `SQLFETCH()`, `SQLLIST()`, `SQLTABLES()`, `SQLTMPL()`. GUI, resource, clipboard, `PUB()`, `SCALL()`, `SENDMSG()`, `NOTICE()`, `MSGBOX()` and `PROMPT()` are out of scope |

Function pages read in task #22 (as of 2026-11-28): [FILL](https://documentation.basis.cloud/BASISHelp/WebHelp/commands/fill_function.htm), [SWAP](https://documentation.basis.cloud/BASISHelp/WebHelp/commands/swap_function.htm), [PCK and UPK](https://documentation.basis.cloud/BASISHelp/WebHelp/commands/upk_function.htm), [SSORT](https://documentation.basis.cloud/BASISHelp/WebHelp/commands/ssort_function.htm), [CRC](https://documentation.basis.cloud/BASISHelp/WebHelp/commands/crc_function.htm), [CVS](https://documentation.basis.cloud/BASISHelp/WebHelp/commands/cvs_function.htm), [ARGV](https://documentation.basis.cloud/BASISHelp/WebHelp/commands/argv_function.htm), [DATE](https://documentation.basis.cloud/BASISHelp/WebHelp/commands/date_function.htm), [JUL](https://documentation.basis.cloud/BASISHelp/WebHelp/commands/jul_function.htm) and the [SQL JUL page](https://documentation.basis.cloud/BASISHelp/WebHelp/b3odbc/SQL/bbjds_jul_function.htm), which gives the one concrete anchor (1721426 is January 1, 1 AD). No page was found by search for `LRC`, `NULL`, `IFF`, `FIELD`, `NFIELD`, `LST`, `STBL`, `INFO`, `PGM`, `CAST`, `KGEN`; each needs a page before it is built. `ENV()`, `MASK()` and `DIMS()` are BBj-only and stay out.

## 5. Page comparison, second pass

Compared against the pages for SWITCH, WHILE, REPEAT, ON, GOSUB, RESTORE, EXITTO (via the GOSUB page) and String Input:

| Area | Doc | Result |
|---|---|---|
| `ON int GOTO/GOSUB` | The index is 0-based: zero or less takes the first target, a value past the end takes the last, a non-integer is error 41 | **Fixed.** Mine was 1-based and did nothing when out of range |
| `SWITCH` | `CASE DEFAULT` matches when reached, so a DEFAULT before a matching value runs first; values are 32-bit integers | **Fixed** for DEFAULT order (the old test assumed DEFAULT ran only if nothing matched; the summary of the page says otherwise, so recheck the page text if this matters). Values may still be strings (extension) |
| `EXITTO lineref` | Leaves a loop or subroutine early; pops one level of the shared FOR/GOSUB/WHILE stack | **Added** as a plain branch. My loops have no shared stack, so nothing is popped |
| `RESTORE` | `RESTORE lineref` (the line need not exist) and `RESTORE 0` | **Fixed.** `RESTORE 0` used to be an error |
| `DREAD` | The verb that reads `DATA` items (the page calls it DREAD, not READ) | **Added.** `READ` without a channel still works as an extension |
| `WHILE`, `REPEAT` | Test position, nesting, early exit only by `EXITTO` | Match. `GOTO` out of a loop is allowed here, where the docs say to use `EXITTO` |
| `GOSUB`/`RETURN` | One shared FOR/GOSUB/WHILE stack | Not shared here (loops keep no stack). `RETURN` without `GOSUB` is my error 49, since the page gives no number |
| String input | Substring input errors (47), `INPUT A$:(len=1,3)` length checks (error 48), `str=lineref` branches | **Open**, part of section 2 item 14 |

Still not compared: `DAY`, `ERR`, integer variables, numeric overflow, rounding, string comparison, `ESCAPE` handling and the full error-number list.

## 6. Suggested order

Done: everyday results, grammar spellings, error handling, logical `AND`/`OR` with the bitwise functions, flow-control and `DATA` pages, `KEY()` family, `DEF FN`, item lists (`array[ALL]`, `*`, `IOLIST`, verify options, channel 0, integer variables), calling programs (`CALL`, `ENTER`, `EXIT`, `RUN`, `RELEASE`, `RESET`, `WAIT`).

In scope and still to do, in the order I would take them (all need your go-ahead):
1. #25 and #23: PRO/5 numeric limits (range ±1E±64 overflow), rounding, string comparison, `DAY`, name length: small, and they change results.
2. #22, remainder: `LST`, `NULL`, `IFF`, `FIELD`, `NFIELD`, `STBL`, `INFO`, `PGM`, `CAST`, `KGEN` and key-form `SSORT`. `FILL`, `SWAP`, `PCK`, `UPK`, `SSORT`, `CRC`, `CVS`, `ARGV` are done.
3. #7 and #20: multiple, duplicate and segmented keys; channel options (`KNUM=`, `IND=`, `DIR=`, `TIM=`, `SIZ=`, `LEN=`, `TBL=`); `EXTRACT`, `FIND`, `LOCK`, `ERASE`, `RENAME`, `INPUTN`.
4. #16 and #18: cursor addressing (CURSOR.md), `SETOPTS`/`OPTS`, bare `PRINT`.
5. Left from #21: `CONTINUE`, `CLEAR`, `BEGIN`, `START`, `SETESC`, `XCALL`, `LOAD`, console-mode `RUN`, and the shared FOR/GOSUB/WHILE stack.
6. Decide: SQL verbs and transactions (large; PRO/5 has SQL access per the 1.05 read.me), and the template field types other than `C` and `N`.
7. #24: the Rust port decision, once the scope above is stable.

Out of scope now: everything in section 0.3.

## 7. Found while building the micro ERP (examples/microerp/, 2026-11-28)

| # | Finding | Doc | Code | Sev |
|---|---|---|---|---|
| 1 | Precision on `CALL` | The CALL page saves and restores precision on `CALL`/`EXIT` but does not list it among the things reset on entry, so a called program starts with the caller's precision | **Fixed.** Used to reset to 16 on every call (tests/test_microerp.py) | done |
| 2 | Text typed into a numeric `INPUT` | The READ/INPUT pages describe verify options, and real BBx may re-prompt | Raises error 26 and leaves the statement. The same difference as section 2 item 14 (failed verify is an error, not a re-prompt) | M |
| 3 | `INPUT` at end of input | Not documented on the pages I read; a terminal never reaches it | Error 2 (end of file). Programs must trap it or loop forever, as the first microerp menu did | L |
| 4 | `READ`/`REMOVE` with a key longer than the file's key size | Not documented | `READ (ch,KEY=k,DOM=lbl)` takes the `DOM=` branch (record not found); a `WRITE` with a long key is error 45. Real behaviour unknown | L |
| 5 | Function-level `ERR=` in `DATE(n:format)` | Every function syntax shows `ERR=lineref` | Not accepted inside the colon form (`DATE(5,ERR=H)` works). Needs a grammar change to `maskCall` | L |
| 6 | Numeric masks | `STR(n:mask)` output is as wide as the mask | Matches, so values need `CVS(...,1)` to left-trim in messages. Recorded here so a program that prints masks inline is not mistaken for a bug | ok |
| 7 | Rewinding a keyed file | Not found on the pages read (`READ` with `KEY=` first key, or `KEYF()`, would do it) | The sample closes and reopens the channel to start a listing from the first key. Whether a plain `READ (ch,KEY=KEYF(ch))` then continues in order here is untested | L |
| 8 | `FOR` loop with a jump into `NEXT` from an error branch (`CLOSE (I,ERR=NEXTCH)` then `NEXTCH: NEXT I`) | Not documented | Works here | ok |
| 9 | `CALL` argument that is `NAME=value` | `CALL` args are expressions, so `A=3` compares | The grammar reads `IDENT=expr` in a `CALL` argument list as an option, so only `ERR=` is allowed and `CALL "p",A=3` is error 45 instead of a comparison | L |

Not found by the sample but worth knowing: a program that calls itself, deep `CALL` nesting (limit 100 here), and `RUN` from inside a called program are untested against real BBx.

## 8. Full microerp test pass (task #28, 2026-11-28)
`tests/test_microerp_full.py` adds 22 scenarios: bad and blank menu choices at every level; customer and item add, duplicate, over-long key, delete rules and list ordering; order line validation, tax rounding, credit-limit boundary, view and invoice; report edge cases (empty files, reorder boundary, average); trapped error keeps channels usable; input ending mid-order; second run keeps data and the order counter; the real command line; a 120-order run (6-digit key ordering, about 1s). Suite: 275 passing.
- **No new interpreter bugs found** in this pass. The only failures were wrong test expectations (mask padding of numeric output, scripted input out of step with the menu loops).
- Not covered: multiple or duplicate keys (#7), cursor addressing (#16), record locking (#20), since the micro ERP does not use them.

## 9. Planned: record locking (added 2026-11-28, not started)
LOCK/UNLOCK, EXTRACT and lock-taking READ options, lock-conflict errors, release on CLOSE/END. Overlaps #20. The SQLite stand-in is single-process, so locks only matter between channels and CALLed programs; the design choice is to be recorded in EXTENSIONS.md. Pages not yet read.

## 10. Compiler/runtime split done (task #34, 2026-11-28)
Source is compiled to an IR tree by `compiler.py`; the runtime reads only that IR and no longer imports antlr4 or bbxgen. Done by giving IR nodes the same class and accessor names as the ANTLR contexts (generated schema), so the visitor code was kept rather than rewritten to a new node API. Compiled `.bbc` files run and CALL/RUN accept them. Still open: a leaner IR (the nodes mirror the grammar, so they are not smaller or faster than the parse tree), and the Rust port decision (#24), for which the IR is now the boundary.
