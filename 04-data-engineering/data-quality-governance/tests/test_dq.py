"""Tests for dq.py: schema compatibility, freshness and volume bands."""
import importlib.util
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOOL = HERE.parent / "tools" / "dq.py"
spec = importlib.util.spec_from_file_location("dq", TOOL)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)


class DqTests(unittest.TestCase):
    def test_identical_schema(self):
        s = mod.parse_schema("id:int,name:str")
        self.assertTrue(mod.schema_check(s, s)["compatible"])

    def test_missing_column_is_breaking(self):
        r = mod.schema_check(mod.parse_schema("id:int,name:str"),
                             mod.parse_schema("id:int"))
        self.assertFalse(r["compatible"])
        self.assertEqual(r["missing"], ["name"])

    def test_type_change_is_breaking(self):
        r = mod.schema_check(mod.parse_schema("id:int"),
                             mod.parse_schema("id:text"))
        self.assertFalse(r["compatible"])
        self.assertEqual(r["type_changed"], ["id"])

    def test_extra_column_is_additive(self):
        r = mod.schema_check(mod.parse_schema("id:int"),
                             mod.parse_schema("id:int,extra:str"))
        self.assertTrue(r["compatible"])
        self.assertEqual(r["extra"], ["extra"])

    def test_fresh_within_sla(self):
        r = mod.freshness("2026-12-03T09:00:00", "2026-12-03T12:00:00", 3)
        self.assertTrue(r["fresh"])
        self.assertAlmostEqual(r["age_hours"], 3.0)

    def test_stale_beyond_sla(self):
        r = mod.freshness("2026-12-03T08:00:00", "2026-12-03T12:00:00", 3)
        self.assertFalse(r["fresh"])
        self.assertAlmostEqual(r["overdue_hours"], 1.0)

    def test_future_timestamp_is_stale(self):
        r = mod.freshness("2026-12-03T13:00:00", "2026-12-03T12:00:00", 3)
        self.assertFalse(r["fresh"])

    def test_volume_within_band(self):
        self.assertTrue(mod.volume(1100, 1000, 0.2)["ok"])

    def test_volume_outside_band(self):
        r = mod.volume(500, 1000, 0.2)
        self.assertFalse(r["ok"])
        self.assertAlmostEqual(r["deviation"], -0.5)

    def test_validation(self):
        with self.assertRaises(mod.DqError):
            mod.parse_schema("")
        with self.assertRaises(mod.DqError):
            mod.parse_schema("id")
        with self.assertRaises(mod.DqError):
            mod.parse_schema("id:int,id:text")
        with self.assertRaises(mod.DqError):
            mod.freshness("not-a-date", "2026-12-03T12:00:00", 3)
        with self.assertRaises(mod.DqError):
            mod.freshness("2026-12-03T09:00:00", "2026-12-03T12:00:00", 0)
        with self.assertRaises(mod.DqError):
            mod.volume(10, 0, 0.1)
        with self.assertRaises(mod.DqError):
            mod.volume(10, 10, 1.0)


if __name__ == "__main__":
    unittest.main()
