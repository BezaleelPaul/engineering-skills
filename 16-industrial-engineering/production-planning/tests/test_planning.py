"""Tests for planning.py: EOQ, safety stock and reorder point."""
import importlib.util
import math
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOOL = HERE.parent / "tools" / "planning.py"
spec = importlib.util.spec_from_file_location("planning", TOOL)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)


class PlanningTests(unittest.TestCase):
    def test_eoq(self):
        r = mod.eoq(10000, 50, 2)
        self.assertAlmostEqual(r["eoq"], math.sqrt(500000))

    def test_eoq_orders(self):
        r = mod.eoq(10000, 50, 2)
        self.assertAlmostEqual(r["orders_per_year"], 10000 / r["eoq"])

    def test_higher_holding_lower_eoq(self):
        low = mod.eoq(10000, 50, 1)["eoq"]
        high = mod.eoq(10000, 50, 4)["eoq"]
        self.assertLess(high, low)

    def test_safety_stock_95(self):
        r = mod.safety(8, 5, 0.95)
        self.assertAlmostEqual(r["z"], 1.6448536, places=6)
        self.assertAlmostEqual(r["safety_stock"], 1.6448536 * 8 * math.sqrt(5),
                               places=6)

    def test_higher_service_more_stock(self):
        low = mod.safety(8, 5, 0.90)["safety_stock"]
        high = mod.safety(8, 5, 0.99)["safety_stock"]
        self.assertGreater(high, low)

    def test_reorder_point(self):
        r = mod.rop(40, 5, 8, 0.95)
        self.assertAlmostEqual(r["lead_demand"], 200)
        self.assertAlmostEqual(r["reorder_point"], 200 + r["safety_stock"])

    def test_zero_variability_needs_no_safety(self):
        self.assertAlmostEqual(mod.safety(0, 5, 0.95)["safety_stock"], 0.0)

    def test_validation(self):
        with self.assertRaises(mod.PlanningError):
            mod.eoq(0, 50, 2)
        with self.assertRaises(mod.PlanningError):
            mod.eoq(10, 0, 2)
        with self.assertRaises(mod.PlanningError):
            mod.safety(-1, 5, 0.95)
        with self.assertRaises(mod.PlanningError):
            mod.safety(8, 0, 0.95)
        with self.assertRaises(mod.PlanningError):
            mod.safety(8, 5, 0.5)
        with self.assertRaises(mod.PlanningError):
            mod.rop(40, 0, 8, 0.95)


if __name__ == "__main__":
    unittest.main()
