"""Tests for pl.py: risk graph, MTTFd bands, achieved PL and gap detection."""
import importlib.util
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOOL = HERE.parent / "tools" / "pl.py"
spec = importlib.util.spec_from_file_location("pl", TOOL)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)


class PlTests(unittest.TestCase):
    def test_risk_graph_s1(self):
        self.assertEqual(mod.required("S1", "F1")["required_pl"], "a")
        self.assertEqual(mod.required("S1", "F2")["required_pl"], "b")

    def test_risk_graph_s2(self):
        self.assertEqual(mod.required("S2", "F1")["required_pl"], "c")
        self.assertEqual(mod.required("S2", "F2", "P1")["required_pl"], "d")
        self.assertEqual(mod.required("S2", "F2", "P2")["required_pl"], "e")

    def test_s2f2_requires_avoidance(self):
        with self.assertRaises(mod.PlError):
            mod.required("S2", "F2")

    def test_band_boundaries(self):
        self.assertEqual(mod.band(3), "low")
        self.assertEqual(mod.band(9.9), "low")
        self.assertEqual(mod.band(10), "medium")
        self.assertEqual(mod.band(30), "high")

    def test_band_range(self):
        with self.assertRaises(mod.PlError):
            mod.band(2)
        with self.assertRaises(mod.PlError):
            mod.band(101)

    def test_achieved_cat3(self):
        self.assertEqual(mod.achieved("3", "medium", "medium")["achieved_pl"], "d")
        self.assertEqual(mod.achieved("3", "high", "medium")["achieved_pl"], "e")
        self.assertEqual(mod.achieved("3", "low", "low")["achieved_pl"], "b")

    def test_achieved_cat4(self):
        self.assertEqual(mod.achieved("4", "low", "high")["achieved_pl"], "c")
        self.assertEqual(mod.achieved("4", "high", "high")["achieved_pl"], "e")

    def test_invalid_category_dc_pair(self):
        with self.assertRaises(mod.PlError):
            mod.achieved("4", "high", "low")
        with self.assertRaises(mod.PlError):
            mod.achieved("2", "high", "high")

    def test_uncovered_combination(self):
        with self.assertRaises(mod.PlError):
            mod.achieved("B", "high", "none")

    def test_check_met(self):
        r = mod.check("d", "3", "medium", "medium")
        self.assertTrue(r["met"])
        self.assertEqual(r["gap"], 0)

    def test_check_gap(self):
        r = mod.check("e", "3", "medium", "medium")
        self.assertFalse(r["met"])
        self.assertEqual(r["gap"], 1)

    def test_validation(self):
        with self.assertRaises(mod.PlError):
            mod.check("f", "3", "medium", "medium")
        with self.assertRaises(mod.PlError):
            mod.achieved("3", "huge", "medium")


if __name__ == "__main__":
    unittest.main()
