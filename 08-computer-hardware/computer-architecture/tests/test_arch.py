"""Tests for arch.py: execution time, effective CPI and speedup."""
import importlib.util
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOOL = HERE.parent / "tools" / "arch.py"
spec = importlib.util.spec_from_file_location("arch", TOOL)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)


class ArchTests(unittest.TestCase):
    def test_execution_time(self):
        r = mod.time(1e9, 1.5, 3)
        self.assertAlmostEqual(r["seconds"], 0.5)

    def test_mips(self):
        r = mod.time(1e9, 1.5, 3)
        self.assertAlmostEqual(r["mips"], 2000.0)

    def test_more_cpi_slower(self):
        low = mod.time(1e9, 1.0, 3)["seconds"]
        high = mod.time(1e9, 2.0, 3)["seconds"]
        self.assertGreater(high, low)

    def test_effective_cpi(self):
        r = mod.cpi(1.0, 0.2, 10)
        self.assertAlmostEqual(r["effective_cpi"], 3.0)

    def test_no_stalls(self):
        self.assertAlmostEqual(mod.cpi(1.0, 0, 10)["effective_cpi"], 1.0)

    def test_speedup(self):
        self.assertAlmostEqual(mod.speedup(10, 4)["speedup"], 2.5)

    def test_validation(self):
        with self.assertRaises(mod.ArchError):
            mod.time(-1, 1, 1)
        with self.assertRaises(mod.ArchError):
            mod.time(1, 0, 1)
        with self.assertRaises(mod.ArchError):
            mod.time(1, 1, 0)
        with self.assertRaises(mod.ArchError):
            mod.cpi(0, 0.1, 1)
        with self.assertRaises(mod.ArchError):
            mod.speedup(0, 1)


if __name__ == "__main__":
    unittest.main()
