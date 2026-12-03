"""Tests for scaffold.py: generation, idempotency, drift and promotion cleanup."""
import importlib.util
import json
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOOL = HERE.parent.parent / "scripts" / "scaffold.py"
spec = importlib.util.spec_from_file_location("scaffold", TOOL)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)

TAXONOMY = {
    "divisions": [
        {
            "division": 6,
            "slug": "electrical-engineering",
            "title": "Electrical Engineering",
            "summary": "x",
            "subdomains": [
                {
                    "id": "ee.circuit-fundamentals",
                    "title": "Circuit Fundamentals",
                    "levels": {"basic": "b", "intermediate": "i",
                               "advanced": "a", "expert": "e"},
                    "prerequisites": ["xd.applied-physics"],
                    "sources": [{"name": "Art of Electronics", "kind": "textbook"}],
                },
                {
                    "id": "ee.power-electronics",
                    "title": "Power Electronics",
                    "levels": {"basic": "b", "intermediate": "i",
                               "advanced": "a", "expert": "e"},
                    "prerequisites": ["ee.circuit-fundamentals"],
                    "sources": [{"name": "Erickson", "kind": "textbook"}],
                },
            ],
        }
    ]
}


def make_root(tmp: Path, authored_refs: list[str]) -> Path:
    root = tmp / "repo"
    (root / "taxonomy").mkdir(parents=True)
    (root / "taxonomy" / "engineering-taxonomy.json").write_text(json.dumps(TAXONOMY))
    skill = root / "06-electrical-engineering" / "circuit-analysis"
    skill.mkdir(parents=True)
    (skill / "metadata.yaml").write_text(
        "name: circuit-analysis\ntaxonomy_refs: [" + ", ".join(authored_refs) + "]\n")
    return root


class ScaffoldTests(unittest.TestCase):
    def test_uncovered_subdomain_gets_a_scaffold(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = make_root(Path(tmp), ["ee.circuit-fundamentals"])
            stats = mod.write(root)
            self.assertEqual(stats["subdomains"], 2)
            self.assertEqual(stats["scaffolded"], 1)
            files = list((root / "scaffolds").glob("*.md"))
            self.assertEqual([p.name for p in files], ["ee.power-electronics.md"])

    def test_scaffold_content_is_a_work_order(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = make_root(Path(tmp), ["ee.circuit-fundamentals"])
            mod.write(root)
            text = (root / "scaffolds" / "ee.power-electronics.md").read_text()
            self.assertIn("status: scaffold", text)
            self.assertIn("ee.circuit-fundamentals", text)
            self.assertIn("Promotion checklist", text)
            self.assertIn("not a capability claim", text)

    def test_idempotent(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = make_root(Path(tmp), [])
            first = mod.write(root)
            second = mod.write(root)
            self.assertEqual(first["scaffolded"], 2)
            self.assertEqual(second["written"], 0)
            self.assertEqual(second["removed"], 0)

    def test_covered_subdomain_removes_scaffold(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = make_root(Path(tmp), [])
            mod.write(root)
            self.assertTrue((root / "scaffolds" / "ee.power-electronics.md").is_file())
            # a real skill lands for that subdomain
            (root / "06-electrical-engineering" / "circuit-analysis" / "metadata.yaml").write_text(
                "name: circuit-analysis\ntaxonomy_refs: [ee.power-electronics]\n")
            stats = mod.write(root)
            self.assertEqual(stats["removed"], 1)
            self.assertFalse((root / "scaffolds" / "ee.power-electronics.md").is_file())

    def test_check_passes_when_current(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = make_root(Path(tmp), ["ee.circuit-fundamentals"])
            mod.write(root)
            self.assertEqual(mod.check(root), [])

    def test_check_detects_missing(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = make_root(Path(tmp), ["ee.circuit-fundamentals"])
            problems = mod.check(root)
            self.assertTrue(any("missing scaffold" in p for p in problems))

    def test_check_detects_stale(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = make_root(Path(tmp), ["ee.circuit-fundamentals"])
            mod.write(root)
            path = root / "scaffolds" / "ee.power-electronics.md"
            path.write_text(path.read_text() + "\nedited by hand\n")
            self.assertTrue(any("stale scaffold" in p for p in mod.check(root)))

    def test_check_detects_orphans(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = make_root(Path(tmp), ["ee.circuit-fundamentals"])
            mod.write(root)
            (root / "scaffolds" / "xx.unknown.md").write_text("---\nstatus: scaffold\n---\n")
            self.assertTrue(any("orphaned" in p for p in mod.check(root)))


if __name__ == "__main__":
    unittest.main()
