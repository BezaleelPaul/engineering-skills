"""Tests for motor.py: power balance, torque and sizing."""
import importlib.util
import math
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOOL = HERE.parent / "tools" / "motor.py"
spec = importlib.util.spec_from_file_location("motor", TOOL)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)


class MotorTests(unittest.TestCase):
    def test_dc_power_balance(self):
        r = mod.dc_balance(48, 10, 3000, 0.15)
        self.assertAlmostEqual(r["p_in"], 480)
        self.assertAlmostEqual(r["p_out"], 0.15 * 3000 * 2 * math.pi / 60)
        self.assertAlmostEqual(r["efficiency"], r["p_out"] / 480)

    def test_losses(self):
        r = mod.dc_balance(48, 10, 3000, 0.15)
        self.assertAlmostEqual(r["losses"], 480 - r["p_out"])

    def test_torque_from_power(self):
        r = mod.torque_from_power(500, 1500)
        expected = 500 / (1500 * 2 * math.pi / 60)
        self.assertAlmostEqual(r["torque"], expected)

    def test_sizing_with_gear_and_efficiency(self):
        r = mod.sizing(2.0, 300, 10, 0.8)
        self.assertAlmostEqual(r["motor_speed_rpm"], 3000)
        self.assertAlmostEqual(r["motor_torque"], 2.0 / (10 * 0.8))
        self.assertAlmostEqual(r["motor_power"], r["motor_torque"] * r["motor_speed_rpm"] * 2 * math.pi / 60)

    def test_sizing_efficiency_raises_torque(self):
        low = mod.sizing(2.0, 300, 10, 0.8)["motor_torque"]
        high = mod.sizing(2.0, 300, 10, 1.0)["motor_torque"]
        self.assertGreater(low, high)

    def test_validation(self):
        with self.assertRaises(mod.MotorError):
            mod.dc_balance(0, 10, 3000, 0.1)
        with self.assertRaises(mod.MotorError):
            mod.torque_from_power(0, 1000)
        with self.assertRaises(mod.MotorError):
            mod.sizing(0, 300, 10)
        with self.assertRaises(mod.MotorError):
            mod.sizing(2, 300, 10, efficiency=0)


if __name__ == "__main__":
    unittest.main()
