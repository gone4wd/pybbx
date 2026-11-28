# Cursor addressing: what the BASIS pages require

Task #16, step 1 (reading the pages). Nothing here is implemented yet except where marked. Pages were read through a summarizer, so a detail may be missing from a summary; items marked "page silent" need a second look.

Sources: [Using Mnemonics](https://documentation.basis.cloud/BASISHelp/WebHelp/usr/Character_Devices/General/using_mnemonics.htm), [Mnemonic groupings](https://documentation.basis.cloud/BASISHelp/WebHelp/mnemonic/mnemonic_groupings.htm), [@(col,row)](https://documentation.basis.cloud/BASISHelp/WebHelp/mnemonic/print/_mn_set_horizontal_and_vertical_position.htm), [@(col)](https://documentation.basis.cloud/BASISHelp/WebHelp/mnemonic/print/_mn_set_horizontal_position.htm), [CS](https://documentation.basis.cloud/BASISHelp/WebHelp/mnemonic/terminal/cs_mn_clear_window.htm), [CL](https://documentation.basis.cloud/BASISHelp/WebHelp/mnemonic/terminal/cl_mn_clear_to_end_of_line.htm), [CE](https://documentation.basis.cloud/BASISHelp/WebHelp/mnemonic/terminal/ce_mn_clear_to_end_of_screen.htm), [UP](https://documentation.basis.cloud/BASISHelp/WebHelp/mnemonic/terminal/up_mn_cursor_up.htm), [LF](https://documentation.basis.cloud/BASISHelp/WebHelp/mnemonic/terminal/lf_mn_line_feed.htm), [BS](https://documentation.basis.cloud/BASISHelp/WebHelp/mnemonic/terminal/bs_mn_backspace_destructive_backspace_mnemonic.htm), [RC](https://documentation.basis.cloud/BASISHelp/WebHelp/mnemonic/terminal/rc_mn_read_cursor.htm), [SCROLL](https://documentation.basis.cloud/BASISHelp/WebHelp/mnemonic/terminal/scroll_mn_set_scrolling_attributes.htm), [WRAP](https://documentation.basis.cloud/BASISHelp/WebHelp/mnemonic/terminal/wrap_mn_set_line_wrapping_attributes.htm), [CURSOR](https://documentation.basis.cloud/BASISHelp/WebHelp/mnemonic/terminal/cursor_mn_cursor_attributes.htm), [BOX](https://documentation.basis.cloud/BASISHelp/WebHelp/mnemonic/terminal/box_mn_print_box.htm), [BR](https://documentation.basis.cloud/BASISHelp/WebHelp/mnemonic/terminal/br_mn_begin_reverse_video_attribute.htm), [SETOPTS](https://documentation.basis.cloud/BASISHelp/WebHelp/commands/setopts_verb.htm), [INPUTE](https://documentation.basis.cloud/BASISHelp/WebHelp/commands/inpute_verb.htm).

## General rules

- A mnemonic is written inside an output list: `PRINT 'CS'`, `PRINT @(12,10),"text",'LF',"more"`. Several can be mixed with strings. Most are 2 or more characters in single quotes; `@` is the exception and takes parentheses.
- Column and row values are **zero-based**.
- An invalid mnemonic, or one that does not apply to the device, is **error 29** (Undefined Mnemonic) when the statement runs.
- Sent to a device that does not support mnemonics, or to a file, a mnemonic is written as bytes: `$1b$` + the text for a 2-character mnemonic, `$1b$` + length + text for 3 to 31 characters, then `$ff$` + argument count and each argument (`$ff$` + 4-byte integer, `$fe$` + 8-byte value, or length + text).
- `'LF'` straight after `PRINT` gives the linefeed before the text.
- BBj 14+: a non-integer to `@()` is error 41 unless `MNEMONIC_INT_ROUNDING` is true, which rounds it.

## Positioning mnemonics

| Mnemonic | Rule |
|---|---|
| `@(col,row)` | Moves the cursor to that column and row. If it falls outside the current scroll region, printed text is lost until the cursor is addressed again. Page silent on valid ranges and error numbers. |
| `@(col)` | Column must be 255 or less. Moves by printing spaces (destructive, overwrites) or backspaces (non-destructive) between the current and the target column. SETOPTS byte 2 bit $80 makes it non-destructive. Page silent on origin and on going left. |
| `'CS'` | Clears all characters, homes the cursor, resets display attributes to default. |
| `'CL'` | Replaces everything from the cursor to the end of the line with spaces; resets attributes. |
| `'CE'` | Clears the scroll region from the cursor to the end of the display; resets modes. |
| `'CH'` | Cursor home (page not read). |
| `'UP'` | Up one line; from the top line it goes to the same column on the **last line of the scroll region**. |
| `'DN'`, `'LT'`, `'RT'`, `'BC'` | Down, left, right, cursor backspace (pages not read; `DN` presumably wraps like `UP`). |
| `'LF'` | Down one line and to column 0. Page silent on scrolling at the bottom. |
| `'CR'` | Carriage return (page not read). |
| `'BS'` | Moves to the previous column and deletes that character. |
| `'RC'` | The terminal sends the cursor position to the program as `<line+32><column+32>` then CR. `FIN()` returns the same. Page gives no example. |
| `'SCROLL'` | `'SCROLL'(col,row,cols,rows)`, `"ON"`, `"OFF"`, `"RESET"`. The region must lie inside the window or the call is error 1. The region's top left is home (0,0) and addressing inside it is relative to home (except `'WINDOW'` and `'MOVE'`). `"OFF"`: after the last line the cursor returns to the first line of the region. |
| `'WRAP'` | `"ON"`: past the last column the cursor goes to the next line. `"OFF"`: it does not. No default is stated. |
| `'CURSOR'` | `"on"`, `"off"`, `"ins"`, `"rep"` (visibility and shape; not on every terminal). |
| `'BOX'` | `'BOX'(col,row,cols,rows{,title{,attribs}})`. Zero cols or rows prints a single line. `attribs` is a string of mnemonics run before the box. |
| `'BR'`/`'ER'` | Reverse video on/off. Related: `'BU'`/`'EU'` underline, `'BB'`/`'EB'` blink, colors (`'RED'`, `'BLUE'`...), `'SF'`/`'SB'`, `'RGB'`, `'RM'` reset, `'ATTR'`. Pages not read. |

## Other behavior that came up

- **SETOPTS byte 2 bit $40:** "A PRINT with no IOLIST outputs a linefeed. By default, linefeeds occur only at the end of a field, so a bare PRINT does nothing." This settles EXTENSIONS C23 for PRO/5: an empty `PRINT` prints nothing unless that bit is set. The interpreter still prints a linefeed.
- **SETOPTS** also changes: mask overflow ($08, byte 2: ignore error 43), `NUM()` spaces ($10), `STR` trailing `#` fill (byte 4 $04), `E` notation leading zero (byte 4 $01), unassigned-variable error 63 (byte 1 $80). `OPTS` reads the 16-byte vector. None implemented.
- **INPUT with positions:** the INPUT verb page was not reachable. `INPUTE col,row,len,pad$,val$` (channel 0 only) is the positioned form: the region may not pass the end of a screen line, the first keystroke replaces the old value, Ctrl-T toggles insert mode. Whether plain `INPUT` accepts `@()` was not found.
- **Not read (pages not fetched):** DN, LT, RT, BC, CR, SP, RM, RGB and the colour pages, `FIN()`, the console-mode INPUT page, and the BBj-only variants (`SETTERM` BBj page exists; PRO/5 page not found).

## What the interpreter does now

- `@(col)` pads with spaces only when moving right and does nothing when moving left (doc: backspaces).
- `@(col,row)` emits an ANSI move only when the console is a terminal, and is silent when output is piped.
- Mnemonics known: `'CS'`, `'LF'`, `'CR'`, `'BEEP'` (not a BASIS name; `'RB'` is the bell). Anything else prints nothing; the docs say error 29.
- No cursor, screen size, scroll region, wrap flag or attribute is tracked.

## Implications for the plan

1. A screen model is needed: rows, columns, cursor, scroll region, wrap flag, attributes, and a cell grid so `'CL'`, `'CE'`, `@(col)` destructive vs non-destructive and `'RC'` can be tested.
2. Zero-based coordinates; error 29 for unknown mnemonics; error 41 for non-integers.
3. SETOPTS is required for correct `@(col)` and bare `PRINT` behavior, so a minimal `SETOPTS`/`OPTS` (byte 2 bits $80 and $40) belongs in this task.
4. Sending mnemonics to files uses the `$1b$` byte encoding.
5. Screen size defaults are not stated on the pages read (80x24 is my assumption).
6. Still to read before building: DN/LT/RT/BC/CR, SP, RM and colour mnemonics, the INPUT verb page, `FIN()`.
