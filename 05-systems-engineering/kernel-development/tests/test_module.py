"""Tests for module.py: reverse-order unwinds, missing and unknown steps."""
import importlib.util
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOOL = HERE.parent / "tools" / "module.py"
spec = importlib.util.spec_from_file_location("module", TOOL)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)


class ModuleTests(unittest.TestCase):
    def test_valid_reverse_unwind(self):
        r = mod.check(["alloc", "lock", "register"],
                      ["deregister", "unlock", "free"])
        self.assertTrue(r["valid"])
        self.assertEqual(r["errors"], [])

    def test_mapping(self):
        r = mod.check(["alloc", "lock"], ["unlock", "free"])
        self.assertTrue(r["valid"])

    def test_wrong_order(self):
        r = mod.check(["alloc", "lock"], ["free", "unlock"])
        self.assertFalse(r["valid"])
        self.assertEqual(r["expected_exit"], ["unlock", "free"])

    def test_missing_release(self):
        r = mod.check(["alloc", "lock"], ["unlock"])
        self.assertFalse(r["valid"])
        self.assertTrue(any("missing" in e for e in r["errors"]))

    def test_extra_release(self):
        r = mod.check(["alloc"], ["free", "unlock"])
        self.assertFalse(r["valid"])
        self.assertTrue(any("unexpected" in e for e in r["errors"]))

    def test_unknown_acquire(self):
        r = mod.check(["teleport"], ["release(teleport)"])
        self.assertFalse(r["valid"])
        self.assertTrue(any("unknown" in e for e in r["errors"]))

    def test_duplicate_acquire(self):
        r = mod.check(["lock", "lock"], ["unlock", "unlock"])
        self.assertFalse(r["valid"])
        self.assertTrue(any("duplicate" in e for e in r["errors"]))

    def test_all_pairs_supported(self):
        steps = list(mod.PAIRS)
        releases = [mod.PAIRS[s] for s in reversed(steps)]
        self.assertTrue(mod.check(steps, releases)["valid"])

    def test_validation(self):
        with self.assertRaises(mod.ModuleError):
            mod.check([], ["free"])
        with self.assertRaises(mod.ModuleError):
            mod.check(["alloc"], [])


if __name__ == "__main__":
    unittest.main()
