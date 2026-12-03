"""Tests for certify.py: demonstration hours and fleet rate."""
import importlib.util
import math
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOOL = HERE.parent / "tools" / "certify.py"
spec = importlib.util.spec_from_file_location("certify", TOOL)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)


class CertifyTests(unittest.TestCase):
    def test_demo_hours(self):
        r = mod.demo(1e-6, 0.95)
        self.assertAlmostEqual(r["hours"], -math.log(0.05) / 1e-6)

    def test_lower_rate_more_hours(self):
        high = mod.demo(1e-5)["hours"]
        low = mod.demo(1e-6)["hours"]
        self.assertGreater(low, high)

    def test_higher_confidence_more_hours(self):
        self.assertGreater(mod.demo(1e-6, 0.99)["hours"],
                           mod.demo(1e-6, 0.90)["hours"])

    def test_fleet_meets(self):
        r = mod.fleet(2, 1_000_000, 1e-5)
        self.assertTrue(r["meets"])

    def test_fleet_exceeds(self):
        r = mod.fleet(20, 1_000_000, 1e-5)
        self.assertFalse(r["meets"])
        self.assertAlmostEqual(r["ratio"], 2.0)

    def test_validation(self):
        with self.assertRaises(mod.CertifyError):
            mod.demo(0)
        with self.assertRaises(mod.CertifyError):
            mod.demo(1e-6, 1.0)
        with self.assertRaises(mod.CertifyError):
            mod.fleet(-1, 100, 1e-5)
        with self.assertRaises(mod.CertifyError):
            mod.fleet(1, 0, 1e-5)
        with self.assertRaises(mod.CertifyError):
            mod.fleet(1, 100, 0)


if __name__ == "__main__":
    unittest.main()
