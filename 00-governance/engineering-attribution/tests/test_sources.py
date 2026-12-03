"""Tests for check_sources.py: missing licences must be rejected."""
import importlib.util
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOOL = HERE.parent / "tools" / "check_sources.py"
spec = importlib.util.spec_from_file_location("check_sources", TOOL)
auditor = importlib.util.module_from_spec(spec)
spec.loader.exec_module(auditor)


def make_skill(root: Path, metadata: str) -> Path:
    skill = root / "skill"
    skill.mkdir()
    (skill / "SKILL.md").write_text("---\nname: skill\n---\n\n# 1. X\n")
    (skill / "metadata.yaml").write_text(metadata)
    return skill


class SourceTests(unittest.TestCase):
    def test_missing_licence_is_an_error(self):
        meta = (
            "name: skill\nsources:\n"
            "  - name: A\n    kind: textbook\n"
            "  - name: B\n    kind: standard\n"
        )
        with tempfile.TemporaryDirectory() as tmp:
            errors, _ = auditor.audit(make_skill(Path(tmp), meta))
            self.assertEqual(len(errors), 2, errors)

    def test_complete_provenance_passes(self):
        meta = (
            "name: skill\nsources:\n"
            "  - name: A\n    kind: textbook\n    license: CC-BY-4.0\n"
            "  - name: B\n    kind: standard\n    license: unknown\n"
        )
        with tempfile.TemporaryDirectory() as tmp:
            errors, warnings = auditor.audit(make_skill(Path(tmp), meta))
            self.assertEqual(errors, [])
            self.assertTrue(any("unverified" in w for w in warnings))

    def test_copyleft_warns(self):
        meta = (
            "name: skill\nsources:\n"
            "  - name: A\n    kind: repository\n    license: GPL-3.0\n"
            "  - name: B\n    kind: standard\n    license: CC-BY-4.0\n"
        )
        with tempfile.TemporaryDirectory() as tmp:
            errors, warnings = auditor.audit(make_skill(Path(tmp), meta))
            self.assertEqual(errors, [])
            self.assertTrue(any("copyleft" in w for w in warnings), warnings)


if __name__ == "__main__":
    unittest.main()
