"""Tests for testcheck.py: detection of vacuous, skipping and sleeping tests."""
import importlib.util
import tempfile
import textwrap
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOOL = HERE.parent / "tools" / "testcheck.py"
spec = importlib.util.spec_from_file_location("testcheck", TOOL)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)


def write(tmp: Path, code: str, name: str = "test_sample.py") -> Path:
    path = tmp / name
    path.write_text(textwrap.dedent(code), encoding="utf-8")
    return path


class TestCheckTests(unittest.TestCase):
    def test_asserting_test_is_clean(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = write(Path(tmp), """
                import unittest
                class T(unittest.TestCase):
                    def test_ok(self):
                        self.assertEqual(1 + 1, 2)
            """)
            findings = mod.scan_file(path)
            self.assertEqual(findings[0]["assertions"], 1)
            self.assertFalse(findings[0]["vacuous"])

    def test_vacuous_test_detected(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = write(Path(tmp), """
                def test_nothing():
                    x = 1 + 1
            """)
            findings = mod.scan_file(path)
            self.assertTrue(findings[0]["vacuous"])
            self.assertIn("vacuous", findings[0]["notes"][0])

    def test_raises_context_counts_as_assertion(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = write(Path(tmp), """
                import pytest
                def test_raises():
                    with pytest.raises(ValueError):
                        int("x")
            """)
            findings = mod.scan_file(path)
            self.assertFalse(findings[0]["vacuous"])

    def test_unittest_assert_raises_counts(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = write(Path(tmp), """
                import unittest
                class T(unittest.TestCase):
                    def test_raises(self):
                        with self.assertRaises(ValueError):
                            int("x")
            """)
            self.assertFalse(mod.scan_file(path)[0]["vacuous"])

    def test_bare_assert_counts(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = write(Path(tmp), "def test_x():\n    assert 1 == 1\n")
            self.assertFalse(mod.scan_file(path)[0]["vacuous"])

    def test_sleep_and_skip_noted(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = write(Path(tmp), """
                import time, unittest
                class T(unittest.TestCase):
                    @unittest.skip("later")
                    def test_a(self):
                        self.assertTrue(True)

                    def test_b(self):
                        time.sleep(1)
                        self.assertTrue(True)
            """)
            notes = {f["test"]: " ".join(f["notes"]) for f in mod.scan_file(path)}
            self.assertIn("skipped", notes["test_a"])
            self.assertIn("sleep", notes["test_b"])

    def test_scan_aggregates_vacuous(self):
        with tempfile.TemporaryDirectory() as tmp:
            write(Path(tmp), "def test_empty():\n    pass\n")
            data = mod.scan(Path(tmp))
            self.assertEqual(data["tests"], 1)
            self.assertEqual(len(data["vacuous"]), 1)

    def test_syntax_error_reported(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = write(Path(tmp), "def broken(:\n")
            with self.assertRaises(mod.TestError):
                mod.scan_file(path)

    def test_missing_path_rejected(self):
        with self.assertRaises(mod.TestError):
            mod.scan(Path("/nonexistent-xyz"))


if __name__ == "__main__":
    unittest.main()
