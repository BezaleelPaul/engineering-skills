"""Tests for linreg.py: recovery, monotone loss and divergence detection."""
import importlib.util
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOOL = HERE.parent / "tools" / "linreg.py"
spec = importlib.util.spec_from_file_location("linreg", TOOL)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)


class LinregTests(unittest.TestCase):
    def test_recovers_known_line(self):
        xs = [float(i) for i in range(11)]
        ys = [3 * x - 2 for x in xs]
        result = mod.fit(xs, ys, lr=0.1, epochs=1500)
        self.assertFalse(result["diverged"])
        self.assertAlmostEqual(result["w"], 3.0, delta=0.05)
        self.assertAlmostEqual(result["b"], -2.0, delta=0.3)

    def test_loss_decreases(self):
        xs = [float(i) for i in range(21)]
        ys = [2 * x + 1 for x in xs]
        result = mod.fit(xs, ys, lr=0.1, epochs=500)
        self.assertLess(result["final_loss"], result["initial_loss"] * 1e-3)

    def test_negative_slope(self):
        xs = [float(i) for i in range(11)]
        ys = [-1.5 * x + 4 for x in xs]
        result = mod.fit(xs, ys, lr=0.1, epochs=1500)
        self.assertAlmostEqual(result["w"], -1.5, delta=0.05)
        self.assertAlmostEqual(result["b"], 4.0, delta=0.3)

    def test_divergence_flagged(self):
        xs = [float(i) for i in range(11)]
        ys = [3 * x - 2 for x in xs]
        result = mod.fit(xs, ys, lr=1e6, epochs=100)
        self.assertTrue(result["diverged"])

    def test_empty_data_rejected(self):
        with self.assertRaises(mod.TrainError):
            mod.fit([], [])

    def test_length_mismatch_rejected(self):
        with self.assertRaises(mod.TrainError):
            mod.fit([1.0, 2.0], [1.0])

    def test_invalid_hyperparameters_rejected(self):
        with self.assertRaises(mod.TrainError):
            mod.fit([1.0], [1.0], lr=0)
        with self.assertRaises(mod.TrainError):
            mod.fit([1.0], [1.0], epochs=0)

    def test_csv_round_trip(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "data.csv"
            path.write_text("x,y\n0,1\n1,3\n2,5\n", encoding="utf-8")
            xs, ys = mod.load_csv(path)
            self.assertEqual(xs, [0.0, 1.0, 2.0])
            self.assertEqual(ys, [1.0, 3.0, 5.0])

    def test_csv_without_header(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "data.csv"
            path.write_text("0,1\n1,3\n", encoding="utf-8")
            xs, ys = mod.load_csv(path)
            self.assertEqual(xs, [0.0, 1.0])

    def test_demo_data_is_exact_line(self):
        xs, ys = mod.demo_data()
        for x, y in zip(xs, ys):
            self.assertAlmostEqual(y, 3 * x - 2)


if __name__ == "__main__":
    unittest.main()
