# Micro ERP

A small order-to-cash system written in the PRO/5 dialect this interpreter targets. It is a test bed: every module leans on a different part of the language, so a regression anywhere shows up here.

Run from the project root:

    python3 bbx_interpreter.py examples/microerp/erp.bbx

Data files (`customers.dat`, `items.dat`, `orders.dat`, `lines.dat`, `control.dat`) are created in `examples/microerp/` on first run. Delete them to start over. Main menu option 5 loads sample customers and items.

## Modules

| File | What it does | Language features it exercises |
|---|---|---|
| `erp.bbx` | Main menu, error trap | `SWITCH`/`CASE`, `CALL`, `SETERR`, `ERR`, `ERRMES()`, `DATE()` |
| `setup.bbx` | Creates files, seeds the order counter | `MKEYED`, `OPEN ... ERR=`, `DOM=`, `EXIT`, `GOSUB` |
| `lib.bbx` | Shared routines (`::OPENALL`, `::MONEY`, `::NEXTNO`, `::PADNUM`, `::REWIND`) | `CALL "file::LABEL"`, `ENTER`, by-reference arguments, `STR()` masks, `PAD`, `CLOSE ... ERR=` |
| `customers.bbx` | Add, view, delete, list customers | keyed `READ`/`WRITE`/`REMOVE`, `KEY()` with `END=`, `UCS`, `CVS`, `FILL` |
| `items.bbx` | Items and stock, receiving | `DEF FN`, masks, record rewrite |
| `orders.bbx` | Enter, view, invoice, list orders | composite keys, credit check, `JUL()`, `DATE()`, `TAB()`, `ROUND` |
| `reports.bbx` | Stock valuation, low stock, balances, sales | file scans, totals |
| `seed.bbx` | Sample data | `DATA`, `DREAD` |

Channels are shared across `CALL`: 1 customers, 2 items, 3 order headers, 4 order lines, 5 control. Each module has its own variables, so names such as `ID$` or `N` can repeat without clashing.

## Business rules

- Customer ids are up to 8 characters, SKUs up to 12; both are upper-cased and trimmed.
- An order line is refused when the quantity exceeds stock or would take the customer over their credit limit (including tax).
- Saving an order lowers stock and adds the order total plus tax (8.25%) to the customer balance.
- A customer with a balance, or an item with stock, cannot be deleted.
- Invoices show a due date of the order date plus the customer's terms.

## Tests

`tests/test_microerp.py` drives the whole system with scripted console input, including order numbering across runs and an unhandled error being trapped by the main menu.

## Findings from building it

- A called program should inherit the caller's `PRECISION` (CALL page); the interpreter used to reset it. Fixed.
- At end of input `INPUT` raises error 2; the main trap ends the session on it, otherwise the menu would loop forever.
- Typing text where a number is expected raises error 26 here. Real BBx may re-prompt (see EXTENSIONS.md, item lists).
