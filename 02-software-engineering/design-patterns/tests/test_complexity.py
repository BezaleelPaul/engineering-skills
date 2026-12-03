"""Tests for complexity.py: thresholds and branch counting."""
import importlib.util
import tempfile
import textwrap
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOOL = HERE.parent / "tools" / "complexity.py"
spec = importlib.util.spec_from_file_location("complexity", TOOL)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)


def write(tmp: Path, code: str) -> Path:
    path = tmp / "sample.py"
    path.write_text(textwrap.dedent(code), encoding="utf-8")
    return path


class ComplexityTests(unittest.TestCase):
    def test_simple_function_is_one(self):
        node = __import__("ast").parse("def f():\n    return 1\n").body[0]
        self.assertEqual(mod.complexity(node), 1)

    def test_branches_count(self):
        node = __import__("ast").parse(
            "def f(x):\n"
            "    if x > 0:\n        return 1\n"
            "    elif x < 0:\n        return -1\n"
            "    return 0\n").body[0]
        self.assertEqual(mod.complexity(node), 3)

    def test_boolean_operands_count(self):
        node = __import__("ast").parse(
            "def f(a, b, c):\n    return a and b and c\n").body[0]
        self.assertEqual(mod.complexity(node), 3)

    def test_loop_and_except_count(self):
        node = __import__("ast").parse(
            "def f(xs):\n"
            "    for x in xs:\n"
            "        try:\n            pass\n"
            "        except ValueError:\n            pass\n"
            "    return 0\n").body[0]
        self.assertEqual(mod.complexity(node), 3)

    def test_flags_over_threshold(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = write(Path(tmp), """
                def busy(x):
                    if x: pass
                    if x: pass
                    if x: pass
                    return x
            """)
            findings = mod.scan_file(path, max_complexity=3, max_lines=100)
            self.assertEqual(len(findings), 1)
            self.assertIn("complexity 4", findings[0]["reasons"][0])

    def test_clean_file_has_no_findings(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = write(Path(tmp), "def f():\n    return 1\n")
            self.assertEqual(mod.scan_file(path, 10, 60), [])

    def test_long_function_flagged(self):
        with tempfile.TemporaryDirectory() as tmp:
            body = "\n".join(f"    x{i} = {i}" for i in range(10))
            path = write(Path(tmp), f"def f():\n{body}\n    return x0\n")
            findings = mod.scan_file(path, 100, max_lines=5)
            self.assertTrue(any("lines" in r for r in findings[0]["reasons"]))

    def test_syntax_error_reported(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = write(Path(tmp), "def broken(:\n")
            with self.assertRaises(mod.ComplexityError):
                mod.scan_file(path, 10, 60)

    def test_missing_path_rejected(self):
        with self.assertRaises(mod.ComplexityError):
            mod.scan(Path("/nonexistent-xyz"), 10, 60)


if __name__ == "__main__":
    unittest.main()
