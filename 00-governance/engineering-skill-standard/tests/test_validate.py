"""Tests for validate_skill.py: a valid skill passes, plausible defects fail."""
import importlib.util
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOOL = HERE.parent / "tools" / "validate_skill.py"
spec = importlib.util.spec_from_file_location("validate_skill", TOOL)
validator = importlib.util.module_from_spec(spec)
spec.loader.exec_module(validator)

SECTIONS = {
    1: "Definition and objectives with a concrete capability statement.",
    2: "Prerequisite knowledge: Python, Git, the taxonomy and the validator.",
    3: "Level classification table mapping L1 to L4 with required evidence.",
    4: "Tools and dependencies listing exact versions and install commands.",
    5: "Engineering methodology describing why the steps are ordered this way.",
    6: "Practical procedures with numbered steps and an observable result each.",
    7: "Common mistakes with symptom, cause and a concrete fix for each one.",
    8: "Real-world example that another engineer can reproduce end to end.",
    9: "Safety and reliability: blast radius, stop conditions and rollback.",
    10: "Assessment and validation: the command that proves the procedure worked.",
    11: "Sources and attribution tied to the steps that depend on them.",
    12: "Competency requirements that move a learner to the next level.",
}


def build_skill(root: Path, name: str = "example-skill", level: int = 2,
                skip_section: int | None = None, wrong_name: bool = False) -> Path:
    skill = root / name
    skill.mkdir(parents=True)
    for d in validator.REQUIRED_DIRS:
        (skill / d).mkdir()
    body = "\n".join(
        f"# {n}. {t.split('.')[0]}\n\n{t}\n"
        for n, t in SECTIONS.items()
        if n != skip_section
    )
    front_name = "other-name" if wrong_name else name
    (skill / "SKILL.md").write_text(
        "---\n"
        f"name: {front_name}\n"
        "description: A sufficiently long description that states the capability and the activation trigger for this skill.\n"
        "---\n\n" + body,
        encoding="utf-8",
    )
    (skill / "metadata.yaml").write_text(
        "name: %s\nversion: 1.0.0\nlevel: %d\ndivision: 01-test\n"
        "status: active\nlicense: CC-BY-4.0\ntaxonomy_refs: [cs.algorithms]\n"
        "sources:\n  - name: Source A\n  - name: Source B\n"
        "validated_by: tools/validate_skill.py\nlast_reviewed: 2026-12-03\n"
        % (name, level),
        encoding="utf-8",
    )
    return skill


class ValidateSkillTests(unittest.TestCase):
    def test_valid_skill_passes(self):
        with tempfile.TemporaryDirectory() as tmp:
            skill = build_skill(Path(tmp))
            self.assertEqual(validator.validate(skill), [])

    def test_missing_section_fails(self):
        with tempfile.TemporaryDirectory() as tmp:
            skill = build_skill(Path(tmp), skip_section=7)
            errors = validator.validate(skill)
            self.assertTrue(any("missing required sections" in e for e in errors), errors)

    def test_name_mismatch_fails(self):
        with tempfile.TemporaryDirectory() as tmp:
            skill = build_skill(Path(tmp), wrong_name=True)
            errors = validator.validate(skill)
            self.assertTrue(any("does not match directory" in e for e in errors), errors)

    def test_invalid_level_fails(self):
        with tempfile.TemporaryDirectory() as tmp:
            skill = build_skill(Path(tmp), level=5)
            errors = validator.validate(skill)
            self.assertTrue(any("level" in e for e in errors), errors)

    def test_missing_directory_fails(self):
        with tempfile.TemporaryDirectory() as tmp:
            skill = build_skill(Path(tmp))
            import shutil
            shutil.rmtree(skill / "benchmarks")
            errors = validator.validate(skill)
            self.assertTrue(any("benchmarks" in e for e in errors), errors)


if __name__ == "__main__":
    unittest.main()
