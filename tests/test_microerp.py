import os
import shutil
import tempfile
import unittest
from bbx_interpreter import run_source

ERP = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "examples", "microerp")


def session(lines, workdir=None):
    """Run examples/microerp/erp.bbx against a data directory with the given console input."""
    d = workdir or tempfile.mkdtemp()
    for f in os.listdir(ERP):
        if f.endswith(".bbx"):
            shutil.copy(os.path.join(ERP, f), d)
    with open(os.path.join(d, "erp.bbx"), encoding="utf-8") as fh:
        out = run_source(fh.read(), stdin_text="\n".join(lines) + "\n", base_dir=d)
    return out, d


class MicroErp(unittest.TestCase):
    def test_sample_data_and_listings(self):
        out, _ = session(["5", "1", "4", "5", "2", "5", "6"])
        self.assertIn("customer ACME", out)
        self.assertIn("2 customer(s)", out)
        self.assertIn("3 item(s)", out)
        self.assertIn("Claw hammer", out)
        self.assertTrue(out.rstrip().endswith("Bye"))

    def test_order_invoice_and_reports(self):
        out, _ = session([
            "5",
            "3", "1", "acme", "HAMMER", "3", "NAILS-1LB", "10", "SAW", "9", "SAW", "2", "", "5",  # order 1
            "3", "3", "1", "5",                                                                     # invoice
            "4", "1", "2", "3", "4", "5", "6"])
        self.assertIn("Only 5 on hand", out)                       # SAW 9 refused
        self.assertIn("Order 000001 saved: 145.50 plus tax 12.00", out)
        self.assertIn("INVOICE 000001", out)
        self.assertIn("Acme Tools", out)
        self.assertIn("Due ", out)
        self.assertIn("Subtotal                                  145.50", out)
        self.assertIn("TOTAL                                     157.50", out)
        self.assertIn("Total stock value", out)
        self.assertIn("SAW", out)
        self.assertIn("1 item(s) at or below the reorder level", out)  # SAW 3 <= 8
        self.assertIn("ACME", out)
        self.assertIn("Total owed 157.50", out)
        self.assertIn("1 order(s), 0 not yet invoiced", out)
        self.assertIn("Net sales 145.50", out)

    def test_credit_limit_and_unknown_ids(self):
        out, _ = session([
            "5",
            "1", "1", "tiny", "Tiny Co", "1 Small St", "10", "50", "5",  # add customer, 50 credit
            "3", "1", "TINY", "HAMMER", "3", "", "5",                       # 55.50 > 50
            "3", "1", "NOBODY", "5",
            "3", "1", "ACME", "NOPE", "", "5",
            "6"])
        self.assertIn("Added TINY", out)
        self.assertIn("Credit limit exceeded", out)
        self.assertIn("No lines, order 000001 not saved", out)
        self.assertIn("Customer NOBODY not found", out)
        self.assertIn("SKU NOPE not found", out)

    def test_data_persists_and_order_numbers_continue(self):
        out1, d = session(["5", "3", "1", "ACME", "HAMMER", "1", "", "5", "6"])
        self.assertIn("Order 000001 saved", out1)
        out2, _ = session(["3", "1", "BETA", "HAMMER", "1", "", "4", "5", "6"], workdir=d)
        self.assertIn("Order 000002 saved", out2)
        self.assertIn("2 order(s)", out2)
        self.assertNotIn("customer ACME", out2)  # no reseed on the second run

    def test_delete_rules(self):
        out, _ = session([
            "5",
            "1", "3", "acme", "5",              # no balance, so delete works
            "3", "1", "BETA", "HAMMER", "1", "", "5",
            "1", "3", "BETA", "5",              # balance owed, so refused
            "2", "4", "HAMMER", "5",            # stock not zero, so refused
            "6"])
        self.assertIn("Deleted ACME", out)
        self.assertIn("Cannot delete: balance is not zero", out)
        self.assertIn("Cannot delete: stock is not zero", out)

    def test_unhandled_error_returns_to_menu(self):
        out, _ = session(["5", "2", "3", "SAW", "abc", "6", "6"])  # text where a number is expected
        self.assertIn("Error 26", out)
        self.assertTrue(out.rstrip().endswith("Bye"))

    def test_end_of_input_ends_session(self):
        out, _ = session(["1"])
        self.assertTrue(out.rstrip().endswith("Bye"))

    def test_precision_is_inherited_by_called_programs(self):
        with tempfile.TemporaryDirectory() as d:
            with open(os.path.join(d, "sub.bbx"), "w") as fh:
                fh.write("PRINT 1/3\nEND\n")
            out = run_source('PRECISION 2\nCALL "sub.bbx"\nPRINT 1/3\n', base_dir=d)
        self.assertEqual(out, "0.33\n0.33\n")


if __name__ == "__main__":
    unittest.main()
