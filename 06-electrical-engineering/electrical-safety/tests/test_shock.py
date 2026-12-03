"""Tests for shock.py: current estimates, thresholds and validation."""
import importlib.util
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOOL = HERE.parent / "tools" / "shock.py"
spec = importlib.util.spec_from_file_location("shock", TOOL)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)


class ShockTests(unittest.TestCase):
    def test_120v_1kohm(self):
        r = mod.body_current(120, 1000)
        self.assertAlmostEqual(r["current_ma"], 120.0)
        self.assertIn("fibrillation", r["effect"])

    def test_low_voltage_is_below_perception(self):
        r = mod.body_current(0.4, 1000)
        self.assertEqual(r["effect"], "below perception")

    def test_threshold_classification(self):
        self.assertIn("let-go", mod.classify(5))
        self.assertIn("respiratory", mod.classify(20))
        self.assertIn("fibrillation", mod.classify(120))
        self.assertIn("severe", mod.classify(500))

    def test_fault_current(self):
        r = mod.fault_current(230, 0.5)
        self.assertAlmostEqual(r["fault_current"], 460)
        self.assertAlmostEqual(r["apparent_power_kva"], 230 * 460 / 1000)

    def test_validation(self):
        with self.assertRaises(mod.SafetyError):
            mod.body_current(-1, 1000)
        with self.assertRaises(mod.SafetyError):
            mod.body_current(120, 0)
        with self.assertRaises(mod.SafetyError):
            mod.fault_current(0, 1)
        with self.assertRaises(mod.SafetyError):
            mod.fault_current(230, 0)


if __name__ == "__main__":
    unittest.main()
