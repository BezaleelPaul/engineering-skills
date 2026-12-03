"""Tests for bench_scale.py: the estimator must recover known exponents."""
import importlib.util
import io
import unittest
from contextlib import redirect_stdout
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOOL = HERE.parent / "tools" / "bench_scale.py"
spec = importlib.util.spec_from_file_location("bench_scale", TOOL)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)


class GrowthTests(unittest.TestCase):
    def test_recovers_quadratic(self):
        samples = [(n, 3.0 * n * n) for n in (100, 200, 400, 800)]
        slope, r2 = mod.fit_exponent(samples)
        self.assertAlmostEqual(slope, 2.0, places=2)
        self.assertGreater(r2, 0.999)

    def test_recovers_linear(self):
        samples = [(n, 0.5 * n) for n in (1000, 2000, 4000, 8000)]
        slope, _ = mod.fit_exponent(samples)
        self.assertAlmostEqual(slope, 1.0, places=2)
        self.assertIn(mod.verdict(slope), {"linear", "linearithmic"})

    def test_rejects_single_point(self):
        with self.assertRaises(ValueError):
            mod.fit_exponent([(100, 0.1)])

    def test_rejects_identical_sizes(self):
        with self.assertRaises(ValueError):
            mod.fit_exponent([(100, 0.1), (100, 0.2)])

    def test_demo_runs(self):
        buf = io.StringIO()
        with redirect_stdout(buf):
            mod.demo()
        self.assertIn("slope=", buf.getvalue())


if __name__ == "__main__":
    unittest.main()
