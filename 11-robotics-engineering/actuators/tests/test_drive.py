"""Tests for drive.py: joint/motor torque, reflected inertia, RMS and power."""
import importlib.util
import math
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOOL = HERE.parent / "tools" / "drive.py"
spec = importlib.util.spec_from_file_location("drive", TOOL)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)


class DriveTests(unittest.TestCase):
    def test_direct_torque(self):
        r = mod.torque(200, 0.05)
        self.assertAlmostEqual(r["joint_torque"], 10.0)
        self.assertAlmostEqual(r["motor_torque"], 10.0)

    def test_gearbox_multiplies_torque(self):
        r = mod.torque(200, 0.05, gear=10)
        self.assertAlmostEqual(r["motor_torque"], 1.0)

    def test_efficiency_costs_torque(self):
        r = mod.torque(200, 0.05, gear=10, efficiency=0.5)
        self.assertAlmostEqual(r["motor_torque"], 2.0)

    def test_reflected_inertia_squared(self):
        r = mod.reflect(0.02, 10)
        self.assertAlmostEqual(r["reflected_inertia"], 0.0002)

    def test_rms_constant_torque(self):
        r = mod.rms([3, 3], [1, 1])
        self.assertAlmostEqual(r["rms_torque"], 3.0)

    def test_rms_duty_weighting(self):
        r = mod.rms([4, 0], [1, 3])
        self.assertAlmostEqual(r["rms_torque"], math.sqrt(16 / 4))

    def test_peak_is_largest_magnitude(self):
        r = mod.rms([-5, 2], [1, 1])
        self.assertAlmostEqual(r["peak_torque"], 5.0)

    def test_power(self):
        self.assertAlmostEqual(mod.power(12, 150)["power"], 1800.0)

    def test_validation(self):
        with self.assertRaises(mod.DriveError):
            mod.torque(1, 0)
        with self.assertRaises(mod.DriveError):
            mod.torque(1, 1, gear=0)
        with self.assertRaises(mod.DriveError):
            mod.torque(1, 1, efficiency=0)
        with self.assertRaises(mod.DriveError):
            mod.rms([1], [1, 2])
        with self.assertRaises(mod.DriveError):
            mod.rms([1], [0])
        with self.assertRaises(mod.DriveError):
            mod.parse_floats("a,b")


if __name__ == "__main__":
    unittest.main()
