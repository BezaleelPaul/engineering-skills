"""Tests for geo.py: Terzaghi factors and bearing capacity."""
import importlib.util
import math
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOOL = HERE.parent / "tools" / "geo.py"
spec = importlib.util.spec_from_file_location("geo", TOOL)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)


class GeoTests(unittest.TestCase):
    def test_factors(self):
        r = mod.bearing(10, 30, 18, 1.5, 1.0)
        phi = math.radians(30)
        nq = math.exp(math.pi * math.tan(phi)) * math.tan(math.pi / 4 + phi / 2) ** 2
        self.assertAlmostEqual(r["nq"], nq)
        self.assertAlmostEqual(r["nc"], (nq - 1) / math.tan(phi))

    def test_qu_terms(self):
        r = mod.bearing(10, 30, 18, 1.5, 1.0)
        expected = 10 * r["nc"] + 18 * 1.0 * r["nq"] + 0.5 * 18 * 1.5 * r["ng"]
        self.assertAlmostEqual(r["qu"], expected)

    def test_allowable(self):
        r = mod.bearing(10, 30, 18, 1.5, 1.0, factor=3)
        self.assertAlmostEqual(r["qa"], r["qu"] / 3)

    def test_wider_footing_higher_capacity(self):
        narrow = mod.bearing(0, 32, 18, 1, 1)["qu"]
        wide = mod.bearing(0, 32, 18, 2, 1)["qu"]
        self.assertGreater(wide, narrow)

    def test_validation(self):
        with self.assertRaises(mod.GeoError):
            mod.bearing(-1, 30, 18, 1.5, 1)
        with self.assertRaises(mod.GeoError):
            mod.bearing(10, 60, 18, 1.5, 1)
        with self.assertRaises(mod.GeoError):
            mod.bearing(10, 30, 0, 1.5, 1)
        with self.assertRaises(mod.GeoError):
            mod.bearing(10, 30, 18, 0, 1)
        with self.assertRaises(mod.GeoError):
            mod.bearing(10, 30, 18, 1.5, 1, factor=1)


if __name__ == "__main__":
    unittest.main()
