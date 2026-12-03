"""Tests for avionics.py: DAL mapping and bus utilisation."""
import importlib.util
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOOL = HERE.parent / "tools" / "avionics.py"
spec = importlib.util.spec_from_file_location("avionics", TOOL)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)


class AvionicsTests(unittest.TestCase):
    def test_dal_catastrophic(self):
        self.assertEqual(mod.dal("catastrophic")["dal"], "A")

    def test_dal_all(self):
        self.assertEqual(mod.dal("hazardous")["dal"], "B")
        self.assertEqual(mod.dal("major")["dal"], "C")
        self.assertEqual(mod.dal("minor")["dal"], "D")
        self.assertEqual(mod.dal("no effect")["dal"], "E")

    def test_dal_case_insensitive(self):
        self.assertEqual(mod.dal("Major")["dal"], "C")

    def test_bus_utilisation(self):
        r = mod.bus(64, 100, 100000)
        self.assertAlmostEqual(r["utilization"], 6400 / 100000)

    def test_bus_over_threshold(self):
        r = mod.bus(1000, 100, 100000)
        self.assertFalse(r["ok"])

    def test_validation(self):
        with self.assertRaises(mod.AvionicsError):
            mod.dal("catastrophic-ish")
        with self.assertRaises(mod.AvionicsError):
            mod.bus(0, 100, 1000)
        with self.assertRaises(mod.AvionicsError):
            mod.bus(64, -1, 1000)
        with self.assertRaises(mod.AvionicsError):
            mod.bus(64, 100, 0)


if __name__ == "__main__":
    unittest.main()
