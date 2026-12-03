"""Tests for score_skill.py: a weak skill must not pass the gates."""
import importlib.util
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOOL = HERE.parent / "tools" / "score_skill.py"
spec = importlib.util.spec_from_file_location("score_skill", TOOL)
scorer = importlib.util.module_from_spec(spec)
spec.loader.exec_module(scorer)


def bare_skill(root: Path) -> Path:
    skill = root / "bare-skill"
    for d in ("fundamentals", "procedures", "examples", "tools", "references",
              "tests", "benchmarks"):
        (skill / d).mkdir(parents=True)
    (skill / "SKILL.md").write_text("---\nname: bare-skill\ndescription: short\n---\n\n# 1. X\n\nTiny.\n")
    (skill / "metadata.yaml").write_text("name: bare-skill\nlevel: 4\n")
    return skill


def decent_skill(root: Path) -> Path:
    skill = root / "decent-skill"
    for d in ("fundamentals", "procedures", "examples", "tools", "references",
              "tests", "benchmarks"):
        (skill / d).mkdir(parents=True)
    sections = "\n".join(
        f"# {i}. Section {i}\n\n" + "Content that is long enough to count. " * 3
        for i in range(1, 13)
    )
    (skill / "SKILL.md").write_text(
        "---\nname: decent-skill\ndescription: A long enough description of a capability and its trigger.\n---\n\n" + sections
    )
    (skill / "metadata.yaml").write_text(
        "name: decent-skill\nlevel: 2\ndivision: 01-test\nstatus: active\n"
        "license: CC-BY-4.0\ntaxonomy_refs: [cs.algorithms]\nlast_reviewed: 2026-12-03\n"
        "sources:\n  - name: A\n  - name: B\n"
    )
    (skill / "procedures" / "procedure.md").write_text(
        "1. Step one\n2. Step two\n3. Step three\n4. Step four\n5. Step five\n\n"
        "Verify the acceptance check. Stop on failure and rollback.\n"
    )
    (skill / "tests" / "test_x.py").write_text(
        "class T:\n    def test(self):\n        assert not invalid_input, 'reject'\n"
    )
    (skill / "examples" / "example.md").write_text("A worked example.\n")
    (skill / "benchmarks" / "protocol.md").write_text("Baseline vs treatment.\n")
    return skill


class ScoreTests(unittest.TestCase):
    def test_bare_skill_fails_gates(self):
        with tempfile.TemporaryDirectory() as tmp:
            result = scorer.score(bare_skill(Path(tmp)))
            self.assertFalse(result["passed"])
            self.assertLess(result["score"], scorer.PASS_SCORE)

    def test_decent_skill_passes_deterministic_checks(self):
        with tempfile.TemporaryDirectory() as tmp:
            result = scorer.score(decent_skill(Path(tmp)))
            self.assertTrue(result["gates"]["structure"])
            self.assertTrue(result["gates"]["tests"])
            self.assertGreaterEqual(result["score"], 70, result)


if __name__ == "__main__":
    unittest.main()
