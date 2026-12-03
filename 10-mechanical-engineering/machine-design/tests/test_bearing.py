"""Tests for bearing.py: L10 life, hours and required rating."""
import importlib.util
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOOL = HERE.parent / "tools" / "bearing.py"
spec = importlib.util.spec_from_file_location("bearing", TOOL)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)


class BearingTests(unittest.TestCase):
    def test_ball_life_revolutions(self):
        r = mod.life(30000, 5000, 1500)
        self.assertAlmostEqual(r["ratio"], 6.0)
        self.assertAlmostEqual(r["million_revs"], 216.0)

    def test_life_hours(self):
        r = mod.life(30000, 5000, 1500)
        self.assertAlmostEqual(r["hours"], 216e6 / (60 * 1500))

    def test_double_load_halves_life_cubed(self):
        base = mod.life(30000, 5000, 1500)["million_revs"]
        heavy = mod.life(30000, 10000, 1500)["million_revs"]
        self.assertAlmostEqual(heavy, base / 8)

    def test_roller_exponent(self):
        ball = mod.life(30000, 5000, 1500, 3.0)["million_revs"]
        roller = mod.life(30000, 5000, 1500, 10 / 3)["million_revs"]
        self.assertGreater(roller, ball)

    def test_required_rating(self):
        r = mod.required(20000, 5000, 1500)
        self.assertAlmostEqual(r["million_revs"], 1800.0)
        self.assertAlmostEqual(r["required_c"], 5000 * 1800 ** (1 / 3))

    def test_required_round_trip(self):
        need = mod.required(10000, 4000, 1000)["required_c"]
        self.assertAlmostEqual(mod.life(need, 4000, 1000)["hours"], 10000, places=3)

    def test_validation(self):
        with self.assertRaises(mod.BearingError):
            mod.life(0, 5000, 1500)
        with self.assertRaises(mod.BearingError):
            mod.life(30000, 0, 1500)
        with self.assertRaises(mod.BearingError):
            mod.life(30000, 5000, 0)
        with self.assertRaises(mod.BearingError):
            mod.required(0, 5000, 1500)


if __name__ == "__main__":
    unittest.main()
