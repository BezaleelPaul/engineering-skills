#!/usr/bin/env python3
"""Scaffold a Standard v1 skill from a taxonomy subdomain.

Usage: new_skill.py --subdomain ee.power-electronics --name buck-converter-design [--division 06]
"""
from __future__ import annotations

import argparse
import json
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "taxonomy" / "engineering-taxonomy.json"
LEVELS = ("basic", "intermediate", "advanced", "expert")
DIRS = ("fundamentals", "procedures", "examples", "tools", "references", "tests", "benchmarks")


def find_subdomain(data: dict, sid: str):
    for div in data["divisions"]:
        for sub in div["subdomains"]:
            if sub["id"] == sid:
                return div, sub
    return None, None


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--subdomain", required=True)
    parser.add_argument("--name", required=True)
    parser.add_argument("--division", help="override division directory, e.g. 06")
    parser.add_argument("--level", type=int, default=1)
    args = parser.parse_args()

    if not DATA.is_file():
        sys.exit(f"missing {DATA}; run scripts/generate.py")
    data = json.loads(DATA.read_text(encoding="utf-8"))
    div, sub = find_subdomain(data, args.subdomain)
    if not sub:
        sys.exit(f"unknown subdomain {args.subdomain!r}")

    div_dir = args.division or f"{div['division']:02d}-{div['slug']}"
    target = ROOT / div_dir / args.name
    if target.exists():
        sys.exit(f"{target} already exists")
    for name in DIRS:
        (target / name).mkdir(parents=True)

    levels_md = "\n".join(
        f"| {i} | {lvl.title()} | {sub['levels'][lvl]} |" for i, lvl in enumerate(LEVELS, 1)
    )
    sources = "\n".join(
        f"- {s['name']} ({s.get('kind', 'reference')})" for s in sub["sources"]
    )
    skill_md = f"""---
name: {args.name}
description: TODO - state the capability and when to activate it (at least 40 characters).
origin: Engineering-Intelligence/engineering-skills
---

# 1. Definition and objectives

TODO: what this skill enables, tied to `{sub['id']}` ({sub['title']}).

# 2. Prerequisite knowledge

TODO: list skills and knowledge required before using this one.

# 3. Level classification

| Level | Name | This skill's target |
|---|---|---|
{levels_md}

Declared level: **{args.level}** (see metadata.yaml).

# 4. Tools and dependencies

TODO: exact tools, versions, and how to install them.

# 5. Engineering methodology

TODO: the reasoning approach, constraints and trade-offs.

# 6. Practical implementation procedures

1. TODO first step with an observable result
2. TODO second step
3. TODO acceptance check
4. TODO what to do on failure
5. TODO rollback / stop condition

# 7. Common mistakes and debugging

TODO: at least three failure modes with detection and fix.

# 8. Real-world examples

TODO: one complete, reproducible example.

# 9. Safety and reliability considerations

TODO: blast radius, permissions, stop conditions.

# 10. Assessment and validation

TODO: the command or measurement that proves the procedure worked.

# 11. Sources and attribution

{sources}

# 12. Competency requirements for progression

TODO: what moves the learner from this level to the next.
"""
    metadata = f"""name: {args.name}
version: 0.1.0
level: {args.level}
division: {div_dir}
status: draft
license: CC-BY-4.0
taxonomy_refs: [{sub['id']}]
sources:
  - name: "{sub['sources'][0]['name']}"
    kind: {sub['sources'][0].get('kind', 'reference')}
    license: unknown
validated_by: 00-governance/engineering-skill-standard/tools/validate_skill.py
last_reviewed: {date.today().isoformat()}
"""
    (target / "SKILL.md").write_text(skill_md, encoding="utf-8")
    (target / "metadata.yaml").write_text(metadata, encoding="utf-8")
    (target / "procedures" / "procedure.md").write_text(
        "# Procedure\n\n1. TODO\n2. TODO\n3. TODO\n4. TODO\n5. TODO\n\n"
        "Acceptance: TODO\nStop condition: TODO\nRollback: TODO\n",
        encoding="utf-8",
    )
    (target / "tests" / "test_acceptance.py").write_text(
        "import unittest\n\n\nclass Acceptance(unittest.TestCase):\n"
        "    def test_placeholder(self):\n"
        "        self.assertTrue(True, 'replace with a real acceptance check')\n\n\n"
        "if __name__ == '__main__':\n    unittest.main()\n",
        encoding="utf-8",
    )
    (target / "benchmarks" / "protocol.md").write_text(
        "# Benchmark protocol\n\nBaseline: no skill. Treatment: this skill.\n"
        "Tasks: 3 easy / 3 medium / 3 hard. Metrics: success rate, cost per success.\n"
        "Status: unbenchmarked.\n",
        encoding="utf-8",
    )
    print(f"created {target.relative_to(ROOT)}")
    print(f"next: validate with 00-governance/engineering-skill-standard/tools/validate_skill.py {target.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
