"""Tests for cpu.py: pipeline speedup and branch cost."""
import importlib.util
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOOL = HERE.parent / "tools" / "cpu.py"
spec = importlib.util.spec_from_file_location("cpu", TOOL)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)


class CpuTests(unittest.TestCase):
    def test_ideal_pipeline_speedup(self):
        r = mod.pipeline(5, 0, 0)
        self.assertAlmostEqual(r["speedup"], 5.0)

    def test_stalls_reduce_speedup(self):
        r = mod.pipeline(5, 0.2, 2)
        self.assertAlmostEqual(r["effective_cpi"], 1.4)
        self.assertAlmostEqual(r["speedup"], 5 / 1.4)

    def test_deeper_pipeline_more_speedup(self):
        shallow = mod.pipeline(3, 0.1, 2)["speedup"]
        deep = mod.pipeline(10, 0.1, 2)["speedup"]
        self.assertGreater(deep, shallow)

    def test_branch_penalty(self):
        r = mod.branch(0.05, 15)
        self.assertAlmostEqual(r["cpi_penalty"], 0.75)
        self.assertAlmostEqual(r["effective_cpi"], 1.75)

    def test_better_prediction_lower_cost(self):
        poor = mod.branch(0.2, 15)["effective_cpi"]
        good = mod.branch(0.02, 15)["effective_cpi"]
        self.assertLess(good, poor)

    def test_validation(self):
        with self.assertRaises(mod.CpuError):
            mod.pipeline(0, 0.1, 2)
        with self.assertRaises(mod.CpuError):
            mod.pipeline(5, 1.5, 2)
        with self.assertRaises(mod.CpuError):
            mod.pipeline(5, 0.1, -1)
        with self.assertRaises(mod.CpuError):
            mod.branch(1.2, 10)
        with self.assertRaises(mod.CpuError):
            mod.branch(0.1, -1)
        with self.assertRaises(mod.CpuError):
            mod.branch(0.1, 10, base_cpi=0)


if __name__ == "__main__":
    unittest.main()
