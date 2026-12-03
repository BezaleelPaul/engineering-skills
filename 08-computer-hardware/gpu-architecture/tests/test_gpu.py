"""Tests for gpu.py: roofline bound and occupancy."""
import importlib.util
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOOL = HERE.parent / "tools" / "gpu.py"
spec = importlib.util.spec_from_file_location("gpu", TOOL)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)


class GpuTests(unittest.TestCase):
    def test_memory_bound(self):
        r = mod.roofline(20, 900, 5)
        self.assertAlmostEqual(r["memory_tflops"], 4.5)
        self.assertEqual(r["achievable_tflops"], 4.5)
        self.assertEqual(r["bound"], "memory")

    def test_compute_bound(self):
        r = mod.roofline(20, 900, 100)
        self.assertEqual(r["bound"], "compute")
        self.assertAlmostEqual(r["achievable_tflops"], 20)

    def test_ridge_point(self):
        r = mod.roofline(20, 900, 1)
        # ridge = 20 / 0.9 ≈ 22.2 FLOP/byte
        self.assertAlmostEqual(r["ridge_intensity"], 20 / 0.9)

    def test_more_bandwidth_raises_memory_roof(self):
        low = mod.roofline(20, 500, 5)["memory_tflops"]
        high = mod.roofline(20, 1000, 5)["memory_tflops"]
        self.assertGreater(high, low)

    def test_occupancy(self):
        self.assertAlmostEqual(mod.occupancy(48, 64)["occupancy"], 0.75)

    def test_validation(self):
        with self.assertRaises(mod.GpuError):
            mod.roofline(0, 900, 5)
        with self.assertRaises(mod.GpuError):
            mod.roofline(20, 0, 5)
        with self.assertRaises(mod.GpuError):
            mod.roofline(20, 900, -1)
        with self.assertRaises(mod.GpuError):
            mod.occupancy(70, 64)
        with self.assertRaises(mod.GpuError):
            mod.occupancy(0, 0)


if __name__ == "__main__":
    unittest.main()
