import tempfile
import unittest
from pathlib import Path

from src.check import compare


class StockTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.stock = Path(tmp.name) / "stock.csv"
        self.basket = Path(tmp.name) / "basket.csv"
        self.basket.write_text("item,need\nA,2\nB,1\n")

    def run_case(self, rows):
        self.stock.write_text("snapshot,store,item,units\n" + rows)
        return compare(self.basket, self.stock)

    def test_sample(self):
        items = compare("examples/basket.csv", "examples/stock.csv")
        self.assertEqual(
            [r["status"] for r in items], ["ready", "short", "unknown", "short"]
        )
        self.assertEqual(items[1]["out_of_stock"], ["MUG"])
        self.assertEqual(items[3]["insufficient"], ["MUG"])
        self.assertEqual(items[3]["unknown"], ["TEA"])

    def test_missing_and_blank(self):
        row = self.run_case("2026-01-01,01,A,\n")[0]
        self.assertEqual(row["unknown"], ["A", "B"])
        self.assertEqual(row["store"], "01")

    def test_zero_and_missing(self):
        row = self.run_case("2026-01-01,S,A,0\n")[0]
        self.assertEqual((row["status"], row["unknown"]), ("short", ["B"]))

    def test_only_unrelated_items(self):
        self.assertEqual(self.run_case("2026-01-01,S,C,2\n")[0]["status"], "unknown")

    def test_invalid_rows(self):
        for bad in ("-1", "1.0", "na", "1,2"):
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                self.run_case("2026-01-01,S,A," + bad)

    def test_mixed_dates(self):
        with self.assertRaises(ValueError):
            self.run_case("2026-01-01,S,A,1\n2026-01-02,S,B,2")

    def test_duplicate(self):
        with self.assertRaises(ValueError):
            self.run_case("2026-01-01,S,A,2\n" * 2)

    def test_bad_basket(self):
        for data in ("", "A,0", "A,2\nA,1", "=X,2"):
            self.basket.write_text("item,need\n" + data)
            with self.assertRaises(ValueError):
                self.run_case("2026-01-01,S,A,2")
