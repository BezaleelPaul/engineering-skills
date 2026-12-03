"""Tests for convergence.py: known orders, extrapolation and refusals."""
import importlib.util
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOOL = HERE.parent / "tools" / "convergence.py"
spec = importlib.util.spec_from_file_location("convergence", TOOL)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)

H = [0.1, 0.05, 0.025]


class ConvergenceTests(unittest.TestCase):
    def test_second_order_recovered(self):
        values = [2 + 3 * h * h for h in H]
        data = mod.analyse(H, values)
        self.assertAlmostEqual(data["observed_order"], 2.0, places=6)
        self.assertAlmostEqual(data["extrapolated"], 2.0, places=9)
        self.assertEqual(data["trend"], "converging")

    def test_first_order_recovered(self):
        values = [1 + 2 * h for h in H]
        data = mod.analyse(H, values)
        self.assertAlmostEqual(data["observed_order"], 1.0, places=6)
        self.assertAlmostEqual(data["extrapolated"], 1.0, places=9)

    def test_negative_order_for_divergent_series(self):
        values = [1 + 1 / h for h in H]
        data = mod.analyse(H, values)
        self.assertLess(data["observed_order"], 0)
        self.assertEqual(data["trend"], "diverging")

    def test_requires_three_samples(self):
        with self.assertRaises(mod.ConvergenceError):
            mod.analyse([0.1, 0.05], [1.0, 1.1])

    def test_requires_decreasing_h(self):
        with self.assertRaises(mod.ConvergenceError):
            mod.analyse([0.05, 0.1, 0.2], [1.0, 1.1, 1.2])

    def test_requires_uniform_refinement(self):
        with self.assertRaises(mod.ConvergenceError):
            mod.analyse([0.1, 0.05, 0.02], [1.0, 1.1, 1.2])

    def test_zero_change_rejected(self):
        with self.assertRaises(mod.ConvergenceError):
            mod.analyse(H, [1.0, 1.0, 1.0])

    def test_mismatched_lengths_rejected(self):
        with self.assertRaises(mod.ConvergenceError):
            mod.analyse(H, [1.0, 1.1])

    def test_gci_shrinks_with_order(self):
        second = mod.analyse(H, [2 + 3 * h * h for h in H])
        first = mod.analyse(H, [1 + 2 * h for h in H])
        self.assertLess(second["gci_percent"], first["gci_percent"])

    def test_parse_list(self):
        self.assertEqual(mod.parse_list("1, 2,3", "h"), [1.0, 2.0, 3.0])
        with self.assertRaises(mod.ConvergenceError):
            mod.parse_list("1,x,3", "h")


if __name__ == "__main__":
    unittest.main()
