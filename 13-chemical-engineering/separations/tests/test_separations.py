"""Tests for separations.py: Fenske stages and required volatility."""
import importlib.util
import math
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOOL = HERE.parent / "tools" / "separations.py"
spec = importlib.util.spec_from_file_location("separations", TOOL)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)


class SeparationTests(unittest.TestCase):
    def test_fenske(self):
        r = mod.fenske(0.95, 0.05, 2.5)
        self.assertAlmostEqual(r["min_stages"],
                               math.log(19 * 19) / math.log(2.5))

    def test_ratio(self):
        self.assertAlmostEqual(mod.ratio(0.95, 0.05), 361)

    def test_higher_volatility_fewer_stages(self):
        easy = mod.fenske(0.95, 0.05, 5)["min_stages"]
        hard = mod.fenske(0.95, 0.05, 1.5)["min_stages"]
        self.assertLess(easy, hard)

    def test_required_alpha(self):
        r = mod.alpha_for(10, 0.95, 0.05)
        # round trip: alpha for N stages should return N via fenske
        self.assertAlmostEqual(mod.fenske(0.95, 0.05, r["required_alpha"])["min_stages"],
                               10, places=9)

    def test_validation(self):
        with self.assertRaises(mod.SeparationError):
            mod.fenske(0.95, 0.05, 1.0)
        with self.assertRaises(mod.SeparationError):
            mod.fenske(0.05, 0.95, 2)
        with self.assertRaises(mod.SeparationError):
            mod.ratio(1.0, 0.1)
        with self.assertRaises(mod.SeparationError):
            mod.ratio(0.5, 0.0)
        with self.assertRaises(mod.SeparationError):
            mod.alpha_for(0, 0.95, 0.05)


if __name__ == "__main__":
    unittest.main()
