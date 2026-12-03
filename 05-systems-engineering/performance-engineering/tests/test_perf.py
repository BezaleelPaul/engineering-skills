"""Tests for perf.py: Amdahl limits, USL scaling and M/M/1 queueing."""
import importlib.util
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOOL = HERE.parent / "tools" / "perf.py"
spec = importlib.util.spec_from_file_location("perf", TOOL)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)


class PerfTests(unittest.TestCase):
    def test_amdahl_value(self):
        r = mod.amdahl(0.9, 8)
        self.assertAlmostEqual(r["speedup"], 1 / (0.1 + 0.9 / 8))

    def test_amdahl_limit(self):
        self.assertAlmostEqual(mod.amdahl(0.9, 8)["limit"], 10.0)

    def test_amdahl_fully_serial(self):
        self.assertAlmostEqual(mod.amdahl(0.0, 8)["speedup"], 1.0)

    def test_amdahl_fully_parallel(self):
        self.assertAlmostEqual(mod.amdahl(1.0, 8)["speedup"], 8.0)

    def test_usl_linear_without_penalties(self):
        self.assertAlmostEqual(mod.usl(0.0, 0.0, 16)["capacity"], 16.0)

    def test_usl_contention_reduces_capacity(self):
        linear = mod.usl(0, 0, 16)["capacity"]
        contended = mod.usl(0, 0.01, 16)["capacity"]
        self.assertLess(contended, linear)

    def test_usl_retrograde(self):
        # enough contention makes more workers reduce capacity
        small = mod.usl(0.01, 0.01, 8)["capacity"]
        large = mod.usl(0.01, 0.01, 64)["capacity"]
        self.assertLess(large, small)

    def test_queue_utilization(self):
        r = mod.queue(800, 1000)
        self.assertAlmostEqual(r["utilization"], 0.8)

    def test_queue_response(self):
        r = mod.queue(800, 1000)
        self.assertAlmostEqual(r["response_seconds"], 0.005)

    def test_queue_length(self):
        self.assertAlmostEqual(mod.queue(800, 1000)["queue_length"], 4.0)

    def test_unstable_queue_rejected(self):
        with self.assertRaises(mod.PerfError):
            mod.queue(1000, 1000)
        with self.assertRaises(mod.PerfError):
            mod.queue(1200, 1000)

    def test_validation(self):
        with self.assertRaises(mod.PerfError):
            mod.amdahl(1.2, 4)
        with self.assertRaises(mod.PerfError):
            mod.amdahl(0.5, 0)
        with self.assertRaises(mod.PerfError):
            mod.usl(-0.1, 0, 4)
        with self.assertRaises(mod.PerfError):
            mod.queue(-1, 1000)


if __name__ == "__main__":
    unittest.main()
