"""Tests for repro_check.py: identical, differing, missing, extra and ignored files."""
import importlib.util
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOOL = HERE.parent / "tools" / "repro_check.py"
spec = importlib.util.spec_from_file_location("repro_check", TOOL)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)


def tree(root: Path, files: dict[str, str]) -> Path:
    for name, content in files.items():
        path = root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content)
    return root


class ReproTests(unittest.TestCase):
    def test_identical_trees(self):
        with tempfile.TemporaryDirectory() as tmp:
            a = tree(Path(tmp) / "a", {"app.bin": "same", "lib/x.o": "obj"})
            b = tree(Path(tmp) / "b", {"app.bin": "same", "lib/x.o": "obj"})
            result = mod.compare(a, b, [])
            self.assertTrue(result["identical"])

    def test_different_content(self):
        with tempfile.TemporaryDirectory() as tmp:
            a = tree(Path(tmp) / "a", {"app.bin": "one"})
            b = tree(Path(tmp) / "b", {"app.bin": "two"})
            result = mod.compare(a, b, [])
            self.assertFalse(result["identical"])
            self.assertEqual(result["different"], ["app.bin"])

    def test_missing_and_extra(self):
        with tempfile.TemporaryDirectory() as tmp:
            a = tree(Path(tmp) / "a", {"a.bin": "x", "only-a.bin": "y"})
            b = tree(Path(tmp) / "b", {"a.bin": "x", "only-b.bin": "z"})
            result = mod.compare(a, b, [])
            self.assertEqual(result["only_left"], ["only-a.bin"])
            self.assertEqual(result["only_right"], ["only-b.bin"])

    def test_ignore_pattern(self):
        with tempfile.TemporaryDirectory() as tmp:
            a = tree(Path(tmp) / "a", {"app.bin": "same", "build.log": "time=1"})
            b = tree(Path(tmp) / "b", {"app.bin": "same", "build.log": "time=2"})
            self.assertFalse(mod.compare(a, b, [])["identical"])
            self.assertTrue(mod.compare(a, b, ["*.log"])["identical"])

    def test_nested_ignore(self):
        with tempfile.TemporaryDirectory() as tmp:
            a = tree(Path(tmp) / "a", {"app.bin": "x", "meta/stamp.txt": "1"})
            b = tree(Path(tmp) / "b", {"app.bin": "x", "meta/stamp.txt": "2"})
            self.assertTrue(mod.compare(a, b, ["meta/*"])["identical"])

    def test_missing_directory_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaises(mod.ReproError):
                mod.compare(Path(tmp) / "nope", Path(tmp), [])

    def test_snapshot_hashes_contents(self):
        with tempfile.TemporaryDirectory() as tmp:
            a = tree(Path(tmp), {"a.txt": "hello"})
            snap = mod.snapshot(a, [])
            self.assertEqual(len(snap["a.txt"]), 64)

    def test_empty_trees_are_identical(self):
        with tempfile.TemporaryDirectory() as tmp:
            a, b = Path(tmp) / "a", Path(tmp) / "b"
            a.mkdir(); b.mkdir()
            self.assertTrue(mod.compare(a, b, [])["identical"])


if __name__ == "__main__":
    unittest.main()
