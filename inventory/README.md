# Inventory demo

A small BBx program that stores items (SKU, description, cost) in a keyed file.

Run from the project root (`bbx/`):

    python3 bbx_interpreter.py inventory/inventory.bbx

Menu: 1 add, 2 look up, 3 delete, 4 list all, 5 quit.
Data is saved in `inventory/inventory.dat` (created on first run; delete it to start over).

Notes: the SKU is the file key and is also stored in the record so the list can print it.
Adding an existing SKU is refused. Items list in SKU order.
