"""Tests for control.py: Ziegler-Nichols and IMC tuning."""
import importlib.util
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOOL = HERE.parent / "tools" / "control.py"
spec = importlib.util.spec_from_file_location("control", TOOL)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)


class ControlTests(unittest.TestCase):
    def test_zn_pid_gain(self):
        r = mod.zn(2, 10, 2, "pid")
        self.assertAlmostEqual(r["kc"], 1.2 * 10 / (2 * 2))

    def test_zn_pid_times(self):
        r = mod.zn(2, 10, 2, "pid")
        self.assertAlmostEqual(r["ti"], 4)
        self.assertAlmostEqual(r["td"], 1)

    def test_zn_pi_has_no_derivative(self):
        r = mod.zn(2, 10, 2, "pi")
        self.assertIsNone(r["td"])
        self.assertAlmostEqual(r["ti"], 6.6)

    def test_zn_p_has_no_integral(self):
        r = mod.zn(2, 10, 2, "p")
        self.assertIsNone(r["ti"])
        self.assertIsNone(r["td"])

    def test_imc_gain(self):
        r = mod.imc(2, 10, 2, 1, "pi")
        self.assertAlmostEqual(r["kc"], 10 / (2 * 3))
        self.assertAlmostEqual(r["ti"], 10)

    def test_imc_pid_derivative(self):
        self.assertAlmostEqual(mod.imc(2, 10, 2, 1, "pid")["td"], 1.0)

    def test_validation(self):
        with self.assertRaises(mod.ControlError):
            mod.zn(0, 10, 2)
        with self.assertRaises(mod.ControlError):
            mod.zn(2, 0, 2)
        with self.assertRaises(mod.ControlError):
            mod.zn(2, 10, 0)
        with self.assertRaises(mod.ControlError):
            mod.zn(2, 10, 2, "magic")
        with self.assertRaises(mod.ControlError):
            mod.imc(2, 10, 2, 0)


if __name__ == "__main__":
    unittest.main()
