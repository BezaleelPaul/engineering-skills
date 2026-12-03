"""Tests for gnc.py: proportional navigation and lead angle."""
import importlib.util
import math
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOOL = HERE.parent / "tools" / "gnc.py"
spec = importlib.util.spec_from_file_location("gnc", TOOL)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)


class GncTests(unittest.TestCase):
    def test_pn_acceleration(self):
        self.assertAlmostEqual(mod.pn(4, 500, 0.01)["acceleration"], 20.0)

    def test_more_los_rate_more_acceleration(self):
        low = mod.pn(4, 500, 0.01)["acceleration"]
        high = mod.pn(4, 500, 0.02)["acceleration"]
        self.assertGreater(high, low)

    def test_lead_angle(self):
        r = mod.lead(200, 600)
        self.assertAlmostEqual(r["lead_angle_deg"], math.degrees(math.asin(1 / 3)))

    def test_equal_speeds_no_lead(self):
        with self.assertRaises(mod.GncError):
            mod.lead(300, 300)

    def test_validation(self):
        with self.assertRaises(mod.GncError):
            mod.pn(0, 500, 0.01)
        with self.assertRaises(mod.GncError):
            mod.pn(4, 0, 0.01)
        with self.assertRaises(mod.GncError):
            mod.lead(0, 600)
        with self.assertRaises(mod.GncError):
            mod.lead(200, 0)


if __name__ == "__main__":
    unittest.main()
