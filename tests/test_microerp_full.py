"""Thorough sessions against examples/microerp: every menu, error paths, rounding, ordering,
persistence, the real command line, and a larger run."""
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time
import unittest
from decimal import Decimal, ROUND_HALF_UP

from tests.test_microerp import ERP, session

ROOT = os.path.dirname(ERP.rsplit(os.sep, 2)[0]) if False else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def money(x):
    return Decimal(x).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)


def tax(x):
    return money(Decimal(x) * Decimal("0.0825"))


class Menus(unittest.TestCase):
    def test_bad_choice_at_every_level(self):
        out, _ = session(["x", "1", "x", "5", "2", "x", "6", "3", "x", "5", "4", "x", "5", "6"])
        for rng in ("1-6", "1-5", "1-6", "1-5", "1-5"):
            self.assertIn(f"Please enter {rng}", out)
        self.assertEqual(out.count("Please enter 1-6"), 2)   # main and items
        self.assertEqual(out.count("Please enter 1-5"), 3)   # customers, orders, reports

    def test_blank_choice_is_not_an_error(self):
        out, _ = session(["", "6"])
        self.assertIn("Please enter 1-6", out)
        self.assertTrue(out.rstrip().endswith("Bye"))


class Customers(unittest.TestCase):
    def test_add_view_duplicate_delete_and_order_of_list(self):
        out, _ = session([
            "1",
            "1", "zed", "Zed Ltd", "1 Z St", "30", "1000",
            "1", "alpha", "Alpha Inc", "2 A St", "15", "250.50",
            "1", "MID", "Mid Co", "3 M St", "0", "0",
            "1", "alpha",                       # duplicate
            "1", "toolongid1",                  # 10 chars
            "1", "",                            # blank id returns
            "2", "alpha", "2", "ghost",
            "4",
            "3", "ghost", "3", "mid", "4",
            "5", "6"])
        self.assertIn("Added ZED", out)
        self.assertIn("Customer ALPHA already exists", out)
        self.assertIn("Id is at most 8 characters", out)
        self.assertIn("ALPHA: Alpha Inc", out)
        self.assertRegex(out, r"terms 15 days, credit limit\s+250\.50\s*, balance\s+0\.00")
        self.assertIn("Customer GHOST not found", out)
        first_list = out[out.index("3 customer(s)"):]
        self.assertIn("Deleted MID", first_list)
        self.assertIn("2 customer(s)", first_list)
        listing = out[out.index("ID        NAME"):out.index("3 customer(s)")]
        self.assertLess(listing.index("ALPHA"), listing.index("MID"))
        self.assertLess(listing.index("MID"), listing.index("ZED"))

    def test_id_is_trimmed_and_upcased(self):
        out, _ = session(["1", "1", "  abc  ", "N", "A", "1", "1", "2", "ABC", "5", "6"])
        self.assertIn("Added ABC", out)
        self.assertIn("ABC: N", out)


class Items(unittest.TestCase):
    def test_add_view_receive_delete(self):
        out, _ = session([
            "2",
            "1", "bolt", "Hex bolt", "0.35", "0.10", "100",
            "1", "BOLT",
            "1", "abcdefghijklm",               # 13 chars
            "2", "bolt",
            "3", "bolt", "250", "3", "bolt", "-5", "3", "bolt", "0", "3", "none",
            "2", "bolt",
            "4", "none",
            "4", "bolt",
            "6", "6"])
        self.assertIn("Added BOLT", out)
        self.assertIn("SKU BOLT already exists", out)
        self.assertIn("SKU is at most 12 characters", out)
        self.assertIn("BOLT now has 250 on hand", out)
        self.assertEqual(out.count("Quantity must be positive"), 2)
        self.assertIn("SKU NONE not found", out)
        self.assertIn("on hand 250", out)
        self.assertRegex(out, r"stock value\s+25\.00")       # 250 x 0.10
        self.assertIn("Cannot delete: stock is not zero", out)

    def test_zero_stock_item_can_be_deleted(self):
        out, d = session(["2", "1", "tmp", "Temp", "1", "1", "0", "4", "tmp", "5", "6"])
        self.assertIn("Deleted TMP", out)
        self.assertIn("0 item(s)", out)


class Orders(unittest.TestCase):
    SEED = ["5"]

    def test_line_validation_messages(self):
        out, _ = session(self.SEED + [
            "3", "1", "ACME",
            "HAMMER", "0", "HAMMER", "-2", "HAMMER", "41", "NOPE", "HAMMER", "1", "", "5", "6"])
        self.assertEqual(out.count("Quantity must be positive"), 2)
        self.assertIn("Only 40 on hand", out)
        self.assertIn("SKU NOPE not found", out)
        self.assertIn("Order 000001 saved: 18.50 plus tax 1.53", out)   # 18.50 x 8.25% = 1.52625

    def test_tax_rounding_half_up(self):
        for amount in ("18.50", "24.00", "4.20"):
            self.assertEqual(tax(amount), money(Decimal(amount) * Decimal("0.0825")))
        out, _ = session(self.SEED + ["3", "1", "ACME", "NAILS-1LB", "7", "", "5", "6"])  # 29.40
        want = tax("29.40")
        self.assertIn(f"plus tax {want}", out)

    def test_credit_limit_exact_boundary(self):
        # BETA credit 2000. HAMMER 18.50 x n plus 8.25% tax; pick n so total+tax is just under, then over.
        n = int(Decimal(2000) / (Decimal("18.50") * Decimal("1.0825")))
        under = Decimal("18.50") * n
        self.assertLessEqual(under + tax(under), 2000)
        out, _ = session(self.SEED + ["2", "3", "HAMMER", "1000", "6",   # stock to 1040+
                                       "3", "1", "BETA", "HAMMER", str(n), "HAMMER", "1", "", "5", "6"])
        self.assertIn("Credit limit exceeded", out)      # the extra unit tips it over
        self.assertIn(f"saved: {money(under):,}", out)

    def test_view_missing_and_invoice_missing(self):
        out, _ = session(self.SEED + ["3", "2", "99", "3", "99", "5", "6"])
        self.assertEqual(out.count("Order 000099 not found"), 2)

    def test_view_and_reprint_invoice_status(self):
        out, _ = session(self.SEED + [
            "3", "1", "ACME", "HAMMER", "2", "SAW", "1", "", "2", "1", "4", "3", "1", "4", "2", "1", "5", "6"])
        self.assertIn("  1  HAMMER", out)
        self.assertIn("  2  SAW", out)
        self.assertIn("OPEN", out.split("INVOICE")[0].rsplit("Order 000001", 1)[1])
        self.assertIn("INVOICED", out.split("INVOICE 000001", 1)[1])

    def test_many_orders_sort_and_count(self):
        script = list(self.SEED) + ["2", "3", "HAMMER", "1000", "6"]
        for _ in range(12):
            script += ["3", "1", "ACME", "HAMMER", "1", "", "5"]
        # also give ACME room: credit 5000, 12 x 20.03 is fine
        script += ["3", "4", "5", "6"]
        out, _ = session(script)
        listing = out[out.index("ORDER   "):]
        numbers = re.findall(r"^(0000\d\d)\s", listing, re.M)
        self.assertEqual(numbers, [f"0000{n:02d}" for n in range(1, 13)])
        self.assertIn("12 order(s)", out)

    def test_balance_accumulates_across_orders(self):
        out, _ = session(self.SEED + [
            "3", "1", "ACME", "HAMMER", "1", "", "1", "ACME", "SAW", "1", "", "5",
            "4", "3", "5", "6"])
        total = money(Decimal("18.50") + tax("18.50")) + money(Decimal("24.00") + tax("24.00"))
        self.assertIn(f"Total owed {total:,}", out)


class Reports(unittest.TestCase):
    def test_valuation_low_stock_boundary(self):
        out, _ = session([
            "2", "1", "A1", "Alpha", "1", "2.50", "4", "1", "A2", "Beta", "1", "1.00", "4",
            "3", "A1", "4", "3", "A2", "3", "6",
            "4", "1", "2", "5", "6"])
        # A1: 4 on hand, reorder 4 (equal counts as low); A2: 3 on hand, reorder 4
        self.assertIn("2 item(s) at or below the reorder level", out)
        self.assertIn("Total stock value", out)
        self.assertIn("10.00", out)   # 4 x 2.50 = 10.00; A2: 3 x 1.00 = 3.00 -> 13.00 total
        self.assertIn("13.00", out)

    def test_empty_files_report_cleanly(self):
        out, _ = session(["4", "1", "2", "3", "4", "5", "6"])
        self.assertIn("0 item(s) at or below the reorder level", out)
        self.assertIn("Total owed 0.00", out)
        self.assertIn("0 order(s), 0 not yet invoiced", out)
        self.assertNotIn("Average order", out)

    def test_sales_summary_average(self):
        out, _ = session(["5", "3", "1", "ACME", "HAMMER", "1", "", "1", "ACME", "SAW", "2", "", "4", "5", "4", "4", "5", "6"])
        net = Decimal("18.50") + Decimal("48.00")
        self.assertIn(f"Net sales {net}", out)
        self.assertIn(f"Average order {money(net / 2)}", out)
        self.assertIn("2 order(s), 2 not yet invoiced", out)


class Robustness(unittest.TestCase):
    def test_error_in_a_module_keeps_channels_working(self):
        out, d = session(["5", "2", "3", "SAW", "abc", "2", "5", "6"])
        self.assertIn("Error 26", out)
        self.assertIn("3 item(s)", out)       # listing still works after the trap

    def test_input_ending_mid_order_stops_cleanly(self):
        out, d = session(["5", "3", "1", "ACME", "HAMMER"])
        self.assertTrue(out.rstrip().endswith("Bye"))

    def test_second_run_does_not_reseed_or_reset_counter(self):
        _, d = session(["5", "3", "1", "ACME", "HAMMER", "1", "", "5", "6"])
        out2, _ = session(["3", "1", "BETA", "NAILS-1LB", "1", "", "4", "5", "6"], workdir=d)
        self.assertIn("Order 000002 saved", out2)
        self.assertIn("000001", out2)

    def test_variables_do_not_leak_between_modules(self):
        # orders.bbx and customers.bbx both use N; the main program's C$ must stay intact
        out, _ = session(["5", "1", "4", "5", "3", "4", "5", "1", "4", "5", "6"])
        self.assertEqual(out.count("2 customer(s)"), 2)
        self.assertEqual(out.count("0 order(s)"), 1)


class CommandLine(unittest.TestCase):
    def test_real_cli_creates_files_and_persists(self):
        d = tempfile.mkdtemp()
        for f in os.listdir(ERP):
            if f.endswith(".bbx"):
                shutil.copy(os.path.join(ERP, f), d)
        script = "5\n3\n1\nACME\nHAMMER\n2\n\n5\n6\n"
        r = subprocess.run([sys.executable, os.path.join(ROOT, "bbx_interpreter.py"), os.path.join(d, "erp.bbx")],
                           input=script, capture_output=True, text=True, timeout=60)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn("Order 000001 saved: 37.00 plus tax 3.05", r.stdout)
        for name in ("customers", "items", "orders", "lines", "control"):
            self.assertTrue(os.path.exists(os.path.join(d, f"{name}.dat")), name)
        r2 = subprocess.run([sys.executable, os.path.join(ROOT, "bbx_interpreter.py"), os.path.join(d, "erp.bbx")],
                            input="3\n4\n5\n6\n", capture_output=True, text=True, timeout=60)
        self.assertIn("1 order(s)", r2.stdout)


class Scale(unittest.TestCase):
    def test_hundred_and_twenty_orders(self):
        script = ["5", "2", "3", "HAMMER", "5000", "6",
                  "1", "5"] if False else ["5", "2", "3", "HAMMER", "5000", "6"]
        # a customer with a very large credit limit
        script += ["1", "1", "BIG", "Big Buyer", "1 Big Rd", "30", "9999999", "5"]
        for _ in range(120):
            script += ["3", "1", "BIG", "HAMMER", "1", "", "5"]
        script += ["3", "4", "5", "4", "4", "5", "6"]
        t = time.time()
        out, _ = session(script)
        elapsed = time.time() - t
        self.assertIn("120 order(s)", out)
        listing = out[out.index("ORDER   "):]
        numbers = re.findall(r"^(\d{6})\s", listing, re.M)
        self.assertEqual(numbers, [f"{n:06d}" for n in range(1, 121)])
        self.assertIn("Order 000120 saved", out)
        self.assertLess(elapsed, 60)


if __name__ == "__main__":
    unittest.main()
