"""Tests for econ.py: NPV, IRR, payback and validation."""
import importlib.util
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOOL = HERE.parent / "tools" / "econ.py"
spec = importlib.util.spec_from_file_location("econ", TOOL)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)

FLOWS = [-1000, 300, 300, 300, 300]


class EconTests(unittest.TestCase):
    def test_npv_zero_rate(self):
        self.assertAlmostEqual(mod.npv(0, FLOWS), 200)

    def test_npv_discounts(self):
        self.assertAlmostEqual(mod.npv(0.10, FLOWS), sum(cf / 1.1 ** t for t, cf in enumerate(FLOWS)))
        self.assertLess(mod.npv(0.10, FLOWS), mod.npv(0, FLOWS))

    def test_irr_makes_npv_zero(self):
        rate = mod.irr(FLOWS)
        self.assertAlmostEqual(mod.npv(rate, FLOWS), 0, places=6)

    def test_irr_reasonable(self):
        self.assertGreater(mod.irr(FLOWS), 0.07)
        self.assertLess(mod.irr(FLOWS), 0.08)

    def test_payback(self):
        r = mod.payback(FLOWS)
        self.assertAlmostEqual(r["payback_years"], 3 + 100 / 300)

    def test_payback_never(self):
        r = mod.payback([-1000, 100, 100])
        self.assertIsNone(r["payback_years"])

    def test_irr_requires_sign_change(self):
        with self.assertRaises(mod.EconError):
            mod.irr([100, 100])
        with self.assertRaises(mod.EconError):
            mod.irr([-100, -100])

    def test_validation(self):
        with self.assertRaises(mod.EconError):
            mod.parse_flows("")
        with self.assertRaises(mod.EconError):
            mod.parse_flows("a,b")
        with self.assertRaises(mod.EconError):
            mod.npv(-1, FLOWS)


if __name__ == "__main__":
    unittest.main()
