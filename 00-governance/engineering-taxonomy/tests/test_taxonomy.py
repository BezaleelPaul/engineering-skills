"""Tests for the generated taxonomy: integrity of ids, edges and inventory."""
import csv
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
DATA = ROOT / "taxonomy" / "engineering-taxonomy.json"
INVENTORY = ROOT / "taxonomy" / "inventory.csv"
LEVELS = {"basic", "intermediate", "advanced", "expert"}


class TaxonomyTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = json.loads(DATA.read_text(encoding="utf-8"))
        cls.subs = {
            s["id"]: s
            for d in cls.data["divisions"]
            for s in d["subdomains"]
        }

    def test_divisions_and_levels(self):
        self.assertEqual(len(self.data["divisions"]), 19)
        self.assertEqual(self.data["levels"], ["basic", "intermediate", "advanced", "expert"])
        for sub in self.subs.values():
            self.assertEqual(set(sub["levels"]), LEVELS, sub["id"])
            for text in sub["levels"].values():
                self.assertGreater(len(text), 40, sub["id"])

    def test_every_prerequisite_exists(self):
        for sid, sub in self.subs.items():
            for pre in sub["prerequisites"]:
                self.assertIn(pre, self.subs, f"{sid} -> {pre}")

    def test_no_cycles(self):
        state = {}

        def visit(node, stack):
            state[node] = 1
            stack.append(node)
            for nxt in self.subs[node]["prerequisites"]:
                if state.get(nxt) == 1:
                    self.fail(f"cycle: {' -> '.join(stack + [nxt])}")
                if state.get(nxt, 0) == 0:
                    visit(nxt, stack)
            stack.pop()
            state[node] = 2

        for node in self.subs:
            if state.get(node, 0) == 0:
                visit(node, [])

    def test_inventory_matches_subdomains(self):
        rows = list(csv.DictReader(INVENTORY.open(encoding="utf-8")))
        self.assertEqual(len(rows), len(self.subs) * 4)
        self.assertEqual({r["subdomain_id"] for r in rows}, set(self.subs))

    def test_every_subdomain_has_sources(self):
        for sub in self.subs.values():
            self.assertTrue(sub["sources"], sub["id"])
            for src in sub["sources"]:
                self.assertTrue(src.get("name"), sub["id"])


if __name__ == "__main__":
    unittest.main()
