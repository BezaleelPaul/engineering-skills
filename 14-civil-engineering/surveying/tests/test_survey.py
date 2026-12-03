"""Tests for survey.py: traverse coordinates, closure and precision."""
import importlib.util
import math
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOOL = HERE.parent / "tools" / "survey.py"
spec = importlib.util.spec_from_file_location("survey", TOOL)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)


class SurveyTests(unittest.TestCase):
    def test_north_leg(self):
        r = mod.traverse([(100, 0)])
        self.assertAlmostEqual(r["north"], 100)
        self.assertAlmostEqual(r["east"], 0)

    def test_east_leg(self):
        r = mod.traverse([(100, 90)])
        self.assertAlmostEqual(r["east"], 100)
        self.assertAlmostEqual(r["north"], 0, places=9)

    def test_diagonal(self):
        r = mod.traverse([(100, 45)])
        self.assertAlmostEqual(r["east"], 100 / math.sqrt(2))
        self.assertAlmostEqual(r["north"], 100 / math.sqrt(2))

    def test_closed_square(self):
        r = mod.traverse([(100, 0), (100, 90), (100, 180), (100, 270)])
        self.assertAlmostEqual(r["closure"], 0, places=9)

    def test_error_and_precision(self):
        r = mod.traverse([(100, 0), (100, 90), (100, 180), (100, 270), (3, 45)])
        self.assertGreater(r["closure"], 0)
        self.assertLess(r["precision"], 1000)

    def test_validation(self):
        with self.assertRaises(mod.SurveyError):
            mod.parse_legs("")
        with self.assertRaises(mod.SurveyError):
            mod.parse_legs("100")
        with self.assertRaises(mod.SurveyError):
            mod.parse_legs("a:45")
        with self.assertRaises(mod.SurveyError):
            mod.parse_legs("-10:45")


if __name__ == "__main__":
    unittest.main()
