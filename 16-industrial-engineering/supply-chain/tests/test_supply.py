"""Tests for supply.py: bullwhip amplification and ABC classification."""
import importlib.util
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOOL = HERE.parent / "tools" / "supply.py"
spec = importlib.util.spec_from_file_location("supply", TOOL)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)


class SupplyTests(unittest.TestCase):
    def test_bullwhip_formula(self):
        # 1 + 2(2/1) + 2(2/1)^2 = 13
        self.assertAlmostEqual(mod.bullwhip(2, 1)["amplification"], 13.0)

    def test_no_lead_no_amplification(self):
        self.assertAlmostEqual(mod.bullwhip(0, 1)["amplification"], 1.0)

    def test_longer_lead_amplifies(self):
        short = mod.bullwhip(1, 1)["amplification"]
        long = mod.bullwhip(3, 1)["amplification"]
        self.assertGreater(long, short)

    def test_abc_classes(self):
        r = mod.abc([100, 50, 30, 10, 5, 5])
        self.assertEqual(r["counts"]["A"], 2)  # 50% and 75% cumulative
        self.assertEqual(r["counts"]["B"], 2)  # 90% and 95%
        self.assertEqual(r["counts"]["C"], 2)

    def test_abc_top_item_is_a(self):
        r = mod.abc([60, 30, 10], cuts=(80, 95))
        self.assertEqual(r["items"][0]["class"], "A")

    def test_single_dominant_item_crosses_into_b(self):
        # cumulative-share rule: 90% alone exceeds the 80% A cut
        r = mod.abc([90, 5, 5], cuts=(80, 95))
        self.assertEqual(r["items"][0]["class"], "B")

    def test_abc_custom_cuts(self):
        r = mod.abc([50, 30, 20], cuts=(50, 80))
        self.assertEqual([i["class"] for i in r["items"]], ["A", "B", "C"])

    def test_valuation(self):
        with self.assertRaises(mod.SupplyError):
            mod.parse_values("")
        with self.assertRaises(mod.SupplyError):
            mod.parse_values("-1,2")
        with self.assertRaises(mod.SupplyError):
            mod.parse_values("0,0")
        with self.assertRaises(mod.SupplyError):
            mod.abc([1, 2], cuts=(90, 80))
        with self.assertRaises(mod.SupplyError):
            mod.bullwhip(-1, 1)
        with self.assertRaises(mod.SupplyError):
            mod.bullwhip(1, 0)


if __name__ == "__main__":
    unittest.main()
