"""Tests for virt.py: exit overhead and shadow page-table memory."""
import importlib.util
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOOL = HERE.parent / "tools" / "virt.py"
spec = importlib.util.spec_from_file_location("virt", TOOL)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)


class VirtTests(unittest.TestCase):
    def test_overhead_percentage(self):
        r = mod.overhead(50000, 2, 1000)
        self.assertAlmostEqual(r["overhead_percent"], 10.0)

    def test_more_exits_more_overhead(self):
        low = mod.overhead(10000, 2, 1000)["overhead_percent"]
        high = mod.overhead(100000, 2, 1000)["overhead_percent"]
        self.assertGreater(high, low)

    def test_saturation(self):
        r = mod.overhead(1_000_000, 2, 1000)
        self.assertTrue(r["saturated"])

    def test_shadow_one_gigabyte(self):
        r = mod.shadow(1, page_kb=4, pte_bytes=8, levels=1)
        self.assertAlmostEqual(r["pages"], 262144)
        self.assertAlmostEqual(r["table_mib"], 2.0)

    def test_shadow_levels_multiply(self):
        one = mod.shadow(1, 4, 8, 1)["table_mib"]
        four = mod.shadow(1, 4, 8, 4)["table_mib"]
        self.assertAlmostEqual(four, one * 4)

    def test_shared_tables_do_not_multiply(self):
        shared = mod.shadow(1, 4, 8, 4, shared=True)
        one = mod.shadow(1, 4, 8, 1)
        self.assertAlmostEqual(shared["table_mib"], one["table_mib"])
        self.assertEqual(shared["factor"], 1)

    def test_validation(self):
        with self.assertRaises(mod.VirtError):
            mod.overhead(1000, 2, 0)
        with self.assertRaises(mod.VirtError):
            mod.overhead(-1, 2, 1000)
        with self.assertRaises(mod.VirtError):
            mod.shadow(0)
        with self.assertRaises(mod.VirtError):
            mod.shadow(1, levels=0)


if __name__ == "__main__":
    unittest.main()
