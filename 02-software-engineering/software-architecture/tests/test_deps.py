"""Tests for deps.py: cycles, fan-out, external imports."""
import importlib.util
import tempfile
import textwrap
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOOL = HERE.parent / "tools" / "deps.py"
spec = importlib.util.spec_from_file_location("deps", TOOL)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)


def tree(root: Path, files: dict[str, str]) -> Path:
    for name, content in files.items():
        path = root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(textwrap.dedent(content), encoding="utf-8")
    return root


class DepsTests(unittest.TestCase):
    def test_clean_tree_has_no_cycles(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = tree(Path(tmp), {
                "pkg/__init__.py": "",
                "pkg/a.py": "import os\n",
                "pkg/b.py": "from pkg import a\n",
            })
            data = mod.report(root)
            self.assertEqual(data["cycles"], [])
            self.assertEqual(data["edges"], 1)

    def test_cycle_detected(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = tree(Path(tmp), {
                "pkg/__init__.py": "",
                "pkg/a.py": "from pkg import b\n",
                "pkg/b.py": "from pkg import a\n",
            })
            data = mod.report(root)
            self.assertEqual(len(data["cycles"]), 1)
            self.assertEqual(set(data["cycles"][0][:-1]), {"pkg.a", "pkg.b"})

    def test_external_imports_ignored(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = tree(Path(tmp), {"pkg/a.py": "import os\nimport requests\n"})
            data = mod.report(root)
            self.assertEqual(data["edges"], 0)
            self.assertEqual(data["fan_out"]["pkg.a"], 0)

    def test_fan_out_counts(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = tree(Path(tmp), {
                "pkg/__init__.py": "",
                "pkg/a.py": "import pkg.b\nimport pkg.c\n",
                "pkg/b.py": "",
                "pkg/c.py": "",
            })
            data = mod.report(root)
            self.assertEqual(data["fan_out"]["pkg.a"], 2)
            self.assertEqual(data["fan_in"]["pkg.b"], 1)

    def test_self_import_ignored(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = tree(Path(tmp), {"pkg/a.py": "import pkg.a\n"})
            data = mod.report(root)
            self.assertEqual(data["fan_out"]["pkg.a"], 0)

    def test_missing_root_rejected(self):
        with self.assertRaises(mod.DepError):
            mod.report(Path("/nonexistent-path-xyz"))

    def test_relative_import_resolved(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = tree(Path(tmp), {
                "pkg/__init__.py": "",
                "pkg/a.py": "from . import b\n",
                "pkg/b.py": "",
            })
            data = mod.report(root)
            self.assertEqual(data["edges"], 1)


if __name__ == "__main__":
    unittest.main()
