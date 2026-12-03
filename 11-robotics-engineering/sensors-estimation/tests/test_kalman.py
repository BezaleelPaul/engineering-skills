"""Tests for kalman.py: gain, fusion and uncertainty reduction."""
import importlib.util
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOOL = HERE.parent / "tools" / "kalman.py"
spec = importlib.util.spec_from_file_location("kalman", TOOL)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)


class KalmanTests(unittest.TestCase):
    def test_equal_uncertainty_averages(self):
        r = mod.step(0, 1, 2, 1)
        self.assertAlmostEqual(r["gain"], 0.5)
        self.assertAlmostEqual(r["mean"], 1.0)
        self.assertAlmostEqual(r["var"], 0.5)

    def test_precise_measurement_dominates(self):
        r = mod.step(0, 1, 10, 0.01)
        self.assertGreater(r["gain"], 0.98)
        self.assertGreater(r["mean"], 9.8)

    def test_prior_dominates_with_noisy_measurement(self):
        r = mod.step(5, 0.01, 100, 100)
        self.assertLess(r["gain"], 0.01)
        self.assertLess(abs(r["mean"] - 5), 1)

    def test_process_noise_increases_gain(self):
        base = mod.step(0, 1, 1, 1, q=0)
        noisy = mod.step(0, 1, 1, 1, q=1)
        self.assertGreater(noisy["gain"], base["gain"])

    def test_repeated_updates_reduce_variance(self):
        r = mod.run(0, 1, [1, 1, 1], 0.5)
        self.assertLess(r["var"], 1.0)

    def test_validation(self):
        with self.assertRaises(mod.KalmanError):
            mod.step(0, -1, 1, 1)
        with self.assertRaises(mod.KalmanError):
            mod.step(0, 1, 1, 0)
        with self.assertRaises(mod.KalmanError):
            mod.run(0, 1, [], 1)
        with self.assertRaises(mod.KalmanError):
            mod.parse_list("a,b")


if __name__ == "__main__":
    unittest.main()
