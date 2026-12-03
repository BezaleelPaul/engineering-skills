"""Tests for pid.py: steady-state error, overshoot and validation."""
import importlib.util
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOOL = HERE.parent / "tools" / "pid.py"
spec = importlib.util.spec_from_file_location("pid", TOOL)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)


class PidTests(unittest.TestCase):
    def test_p_only_has_steady_state_error(self):
        r = mod.simulate(2, 0.5, kp=4, ki=0, kd=0, dt=0.01, steps=3000)
        self.assertGreater(r["steady_state_error"], 0.0)
        self.assertAlmostEqual(r["final"], 8 / 9, places=2)

    def test_pi_removes_steady_state_error(self):
        r = mod.simulate(2, 0.5, kp=4, ki=2, kd=0, dt=0.01, steps=5000)
        self.assertLess(abs(r["steady_state_error"]), 1e-3)

    def test_more_gain_less_steady_error(self):
        low = mod.simulate(2, 0.5, kp=2, ki=0, kd=0, dt=0.01, steps=3000)
        high = mod.simulate(2, 0.5, kp=8, ki=0, kd=0, dt=0.01, steps=3000)
        self.assertLess(high["steady_state_error"], low["steady_state_error"])

    def test_overshoot_reported(self):
        r = mod.simulate(2, 0.5, kp=20, ki=5, kd=0, dt=0.01, steps=3000)
        self.assertGreaterEqual(r["overshoot_percent"], 0.0)

    def test_input_limit_respected(self):
        r = mod.simulate(2, 0.5, kp=100, ki=50, kd=0, dt=0.01, steps=3000,
                         limit=5)
        self.assertLessEqual(r["peak_input"], 5.0 + 1e-9)

    def test_settle_time_present(self):
        r = mod.simulate(2, 0.5, kp=4, ki=2, kd=0.1, dt=0.01, steps=5000)
        self.assertIsNotNone(r["settle_time"])

    def test_validation(self):
        with self.assertRaises(mod.PidError):
            mod.simulate(1, 0, 1, 1, 0, 0.01, 100)
        with self.assertRaises(mod.PidError):
            mod.simulate(1, 1, 1, 1, 0, 0, 100)
        with self.assertRaises(mod.PidError):
            mod.simulate(1, 1, 1, 1, 0, 0.01, 5)


if __name__ == "__main__":
    unittest.main()
