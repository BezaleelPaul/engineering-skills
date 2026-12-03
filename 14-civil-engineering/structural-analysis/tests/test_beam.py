"""Tests for beam.py: reactions, moments and deflections."""
import importlib.util
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOOL = HERE.parent / "tools" / "beam.py"
spec = importlib.util.spec_from_file_location("beam", TOOL)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)


class BeamTests(unittest.TestCase):
    def test_point_reaction(self):
        self.assertAlmostEqual(mod.point(10, 6, 20000)["reaction"], 5.0)

    def test_point_moment(self):
        self.assertAlmostEqual(mod.point(10, 6, 20000)["moment"], 15.0)

    def test_point_deflection(self):
        self.assertAlmostEqual(mod.point(10, 6, 20000)["deflection"],
                               10 * 216 / (48 * 20000))

    def test_udl_reaction(self):
        self.assertAlmostEqual(mod.udl(10, 6, 20000)["reaction"], 30.0)

    def test_udl_moment(self):
        self.assertAlmostEqual(mod.udl(10, 6, 20000)["moment"], 45.0)

    def test_udl_deflection(self):
        self.assertAlmostEqual(mod.udl(10, 6, 20000)["deflection"],
                               5 * 10 * 1296 / (384 * 20000))

    def test_longer_span_more_deflection(self):
        short = mod.point(10, 4, 20000)["deflection"]
        long = mod.point(10, 8, 20000)["deflection"]
        self.assertGreater(long, short)

    def test_validation(self):
        with self.assertRaises(mod.BeamError):
            mod.point(0, 6, 20000)
        with self.assertRaises(mod.BeamError):
            mod.point(10, 0, 20000)
        with self.assertRaises(mod.BeamError):
            mod.point(10, 6, 0)
        with self.assertRaises(mod.BeamError):
            mod.udl(0, 6, 20000)


if __name__ == "__main__":
    unittest.main()
