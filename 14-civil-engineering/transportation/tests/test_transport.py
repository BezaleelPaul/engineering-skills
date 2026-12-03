"""Tests for transport.py: stopping sight distance."""
import importlib.util
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOOL = HERE.parent / "tools" / "transport.py"
spec = importlib.util.spec_from_file_location("transport", TOOL)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)


class TransportTests(unittest.TestCase):
    def test_ssd_terms(self):
        r = mod.ssd(100, 0.35, 0)
        v = 100 / 3.6
        self.assertAlmostEqual(r["reaction_distance"], v * 2.5)
        self.assertAlmostEqual(r["braking"], v * v / (2 * 9.80665 * 0.35))

    def test_higher_speed_longer_distance(self):
        low = mod.ssd(60, 0.35)["ssd"]
        high = mod.ssd(120, 0.35)["ssd"]
        self.assertGreater(high, low)

    def test_downgrade_longer(self):
        flat = mod.ssd(100, 0.35, 0)["ssd"]
        down = mod.ssd(100, 0.35, -0.05)["ssd"]
        self.assertGreater(down, flat)

    def test_uphill_shorter(self):
        flat = mod.ssd(100, 0.35, 0)["ssd"]
        up = mod.ssd(100, 0.35, 0.05)["ssd"]
        self.assertLess(up, flat)

    def test_validation(self):
        with self.assertRaises(mod.TransportError):
            mod.ssd(0, 0.35)
        with self.assertRaises(mod.TransportError):
            mod.ssd(100, 0)
        with self.assertRaises(mod.TransportError):
            mod.ssd(100, 0.35, grade=0.2)
        with self.assertRaises(mod.TransportError):
            mod.ssd(100, 0.35, grade=-0.35)
        with self.assertRaises(mod.TransportError):
            mod.ssd(100, 0.35, reaction=0)


if __name__ == "__main__":
    unittest.main()
