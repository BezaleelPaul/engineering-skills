"""Tests for driver.py: bitfield extract/set and ring occupancy."""
import importlib.util
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOOL = HERE.parent / "tools" / "driver.py"
spec = importlib.util.spec_from_file_location("driver", TOOL)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)


class DriverTests(unittest.TestCase):
    def test_extract_field(self):
        # 0x1234 = 0001 0010 0011 0100; bits 4..6 = 0b011 = 3
        r = mod.field(0x1234, 4, 3)
        self.assertEqual(r["field"], 3)
        self.assertEqual(r["mask"], 0x70)

    def test_extract_single_bit(self):
        self.assertEqual(mod.field(0b100, 2, 1)["field"], 1)
        self.assertEqual(mod.field(0b011, 2, 1)["field"], 0)

    def test_set_replaces_only_the_field(self):
        r = mod.set_field(0x1234, 4, 3, 5)
        self.assertEqual(mod.field(r["value"], 4, 3)["field"], 5)
        # neighbours unchanged
        self.assertEqual(mod.field(r["value"], 0, 4)["field"], 0x4)
        self.assertEqual(mod.field(r["value"], 7, 9)["field"],
                         mod.field(0x1234, 7, 9)["field"])

    def test_set_to_zero(self):
        r = mod.set_field(0xFFFF, 8, 8, 0)
        self.assertEqual(r["value"], 0x00FF)

    def test_ring_occupancy(self):
        r = mod.ring(1024, 1100, 100)
        self.assertEqual(r["occupancy"], 1000)
        self.assertEqual(r["free"], 24)

    def test_ring_empty_and_full(self):
        self.assertTrue(mod.ring(8, 100, 100)["empty"])
        self.assertTrue(mod.ring(8, 108, 100)["full"])

    def test_ring_inconsistent_counters(self):
        with self.assertRaises(mod.DriverError):
            mod.ring(8, 100, 200)
        with self.assertRaises(mod.DriverError):
            mod.ring(8, 200, 100)

    def test_validation(self):
        with self.assertRaises(mod.DriverError):
            mod.field(1, -1, 2)
        with self.assertRaises(mod.DriverError):
            mod.field(1, 0, 0)
        with self.assertRaises(mod.DriverError):
            mod.field(1, 63, 2)
        with self.assertRaises(mod.DriverError):
            mod.set_field(0, 0, 2, 4)
        with self.assertRaises(mod.DriverError):
            mod.parse_int("zzz")


if __name__ == "__main__":
    unittest.main()
