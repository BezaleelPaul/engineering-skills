"""Tests for space.py: rocket equation, orbit and Hohmann transfer."""
import importlib.util
import math
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOOL = HERE.parent / "tools" / "space.py"
spec = importlib.util.spec_from_file_location("space", TOOL)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)


class SpaceTests(unittest.TestCase):
    def test_rocket_equation(self):
        r = mod.rocket(300, 1000, 100)
        self.assertAlmostEqual(r["delta_v"], 300 * 9.80665 * math.log(10))

    def test_more_isp_more_delta_v(self):
        low = mod.rocket(250, 1000, 100)["delta_v"]
        high = mod.rocket(350, 1000, 100)["delta_v"]
        self.assertGreater(high, low)

    def test_orbit_velocity(self):
        r = mod.orbit(400)
        self.assertAlmostEqual(r["velocity_km_s"],
                               math.sqrt(398600.4418 / 6771))

    def test_higher_orbit_slower(self):
        self.assertLess(mod.orbit(2000)["velocity_km_s"],
                        mod.orbit(400)["velocity_km_s"])

    def test_hohmann_two_burns(self):
        r = mod.hohmann(6771, 42164)
        self.assertGreater(r["dv1"], 0)
        self.assertGreater(r["dv2"], 0)
        self.assertAlmostEqual(r["total"], r["dv1"] + r["dv2"])

    def test_hohmann_transfer_time(self):
        r = mod.hohmann(6771, 42164)
        self.assertGreater(r["transfer_s"], 0)

    def test_validation(self):
        with self.assertRaises(mod.SpaceError):
            mod.rocket(0, 1000, 100)
        with self.assertRaises(mod.SpaceError):
            mod.rocket(300, 100, 100)
        with self.assertRaises(mod.SpaceError):
            mod.orbit(-1)
        with self.assertRaises(mod.SpaceError):
            mod.hohmann(0, 100)
        with self.assertRaises(mod.SpaceError):
            mod.hohmann(100, 100)


if __name__ == "__main__":
    unittest.main()
