"""Tests for flight.py: climb rate, load factor and turn radius."""
import importlib.util
import math
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOOL = HERE.parent / "tools" / "flight.py"
spec = importlib.util.spec_from_file_location("flight", TOOL)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)


class FlightTests(unittest.TestCase):
    def test_climb_rate(self):
        r = mod.climb(20000, 15000, 100, 50000)
        self.assertAlmostEqual(r["roc"], 5000 * 100 / 50000)

    def test_no_excess_thrust_no_climb(self):
        self.assertAlmostEqual(mod.climb(10000, 10000, 100, 50000)["roc"], 0.0)

    def test_descent_negative(self):
        self.assertLess(mod.climb(5000, 10000, 100, 50000)["roc"], 0)

    def test_load_factor(self):
        r = mod.turn(100, 60)
        self.assertAlmostEqual(r["load_factor"], 2.0)

    def test_turn_radius(self):
        r = mod.turn(100, 60)
        # n=2 -> sqrt(3); R = 10000/(9.80665*sqrt(3))
        self.assertAlmostEqual(r["radius"], 10000 / (9.80665 * math.sqrt(3)))

    def test_steeper_turn_smaller_radius(self):
        shallow = mod.turn(100, 20)["radius"]
        steep = mod.turn(100, 60)["radius"]
        self.assertLess(steep, shallow)

    def test_validation(self):
        with self.assertRaises(mod.FlightError):
            mod.climb(1000, 500, 0, 1000)
        with self.assertRaises(mod.FlightError):
            mod.climb(1000, 500, 100, 0)
        with self.assertRaises(mod.FlightError):
            mod.turn(0, 30)
        with self.assertRaises(mod.FlightError):
            mod.turn(100, 90)


if __name__ == "__main__":
    unittest.main()
