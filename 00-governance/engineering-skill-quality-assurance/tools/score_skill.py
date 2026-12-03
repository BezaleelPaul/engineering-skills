#!/usr/bin/env python3
"""Deterministic rubric scorer for ESR skills.

Usage: score_skill.py <skill-dir> [--json]
Exit 0 if all hard gates pass and score >= 70, else 1.

This scores what can be checked mechanically. Human review is still required for
sections marked MANUAL; the scorer prints the outstanding manual checks.
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

WEIGHTS = {
    "structure": 20,
    "procedure": 20,
    "tests": 20,
    "provenance": 15,
    "metadata": 10,
    "examples": 10,
    "benchmark": 5,
}
PASS_SCORE = 70


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8") if path.is_file() else ""


def score(skill: Path) -> dict:
    checks: list[dict] = []

    def add(name, points, ok, note=""):
        checks.append({"check": name, "points": points, "ok": bool(ok), "note": note})

    md = read(skill / "SKILL.md")
    meta = read(skill / "metadata.yaml")

    # structure
    sections = {int(n) for n in re.findall(r"^#\s+(\d{1,2})\.\s+\S", md, re.MULTILINE)}
    add("all 12 sections present", 8, set(range(1, 13)) <= sections, f"found {len(sections)}")
    dirs = ["fundamentals", "procedures", "examples", "tools", "references", "tests", "benchmarks"]
    add("required directories", 6, all((skill / d).is_dir() for d in dirs))
    add("frontmatter name matches dir", 6, f"name: {skill.name}" in md)

    # procedure
    proc = read(skill / "procedures" / "procedure.md") or md
    numbered = len(re.findall(r"^\s*\d+\.\s+\S", proc, re.MULTILINE))
    add("numbered procedure steps (>=5)", 10, numbered >= 5, f"{numbered} steps")
    add("acceptance/check language", 6, bool(re.search(r"acceptance|verify|check", proc, re.I)))
    add("stop conditions / rollback", 4, bool(re.search(r"stop|rollback|abort|revert", proc, re.I)))

    # tests
    test_files = list((skill / "tests").glob("*.py")) + list((skill / "tests").glob("*.sh"))
    add("test artefacts exist", 8, bool(test_files), f"{len(test_files)} files")
    test_text = "\n".join(read(p) for p in test_files)
    add("negative/failure assertion", 6, bool(re.search(r"assert.*(fail|invalid|reject|raise)", test_text, re.I)))
    add("tests are runnable (entrypoint)", 6, "unittest" in test_text or "__main__" in test_text or test_files and test_files[0].suffix == ".sh")

    # provenance
    sources = re.findall(r"^\s+-\s+name:", meta, re.MULTILINE)
    add("metadata sources (>=2)", 8, len(sources) >= 2, f"{len(sources)} sources")
    add("licence declared", 4, "license:" in meta)
    add("taxonomy refs declared", 3, "taxonomy_refs:" in meta)

    # metadata
    add("level declared 1-4", 4, bool(re.search(r"^level:\s*[1-4]\s*$", meta, re.MULTILINE)))
    add("status + last_reviewed", 6, "status:" in meta and "last_reviewed:" in meta)

    # examples
    ex = [p for p in (skill / "examples").rglob("*") if p.is_file()]
    add("worked example present", 10, len(ex) > 0, f"{len(ex)} files")

    # benchmark
    bench = read(skill / "benchmarks" / "protocol.md")
    add("benchmark protocol or unbenchmarked note", 5, bool(bench) or "unbenchmarked" in meta)

    total = sum(c["points"] for c in checks if c["ok"])
    gates = {
        "structure": all(c["ok"] for c in checks if c["check"].startswith(("all 12", "required directories"))),
        "tests": any(c["ok"] for c in checks if c["check"] == "test artefacts exist"),
        "provenance": len(sources) >= 2,
    }
    passed = total >= PASS_SCORE and all(gates.values())
    return {
        "skill": skill.name,
        "score": total,
        "max": sum(WEIGHTS.values()),
        "gates": gates,
        "passed": passed,
        "checks": checks,
        "manual_review_required": [
            "Level claim vs evidence (sections 3 and 10)",
            "Independence: second reviewer reproduces the example",
            "Safety: blast radius and stop conditions",
            "Does the skill beat a no-skill baseline? (value gate)",
        ],
    }


def main(argv: list[str]) -> int:
    if not argv:
        print("usage: score_skill.py <skill-dir> [--json]", file=sys.stderr)
        return 2
    result = score(Path(argv[0]).resolve())
    if "--json" in argv:
        print(json.dumps(result, indent=2))
    else:
        for check in result["checks"]:
            mark = "PASS" if check["ok"] else "FAIL"
            note = f" ({check['note']})" if check["note"] else ""
            print(f"[{mark}] {check['check']}{note}  +{check['points'] if check['ok'] else 0}")
        print(f"\nscore {result['score']}/{result['max']}  gates={result['gates']}")
        print("manual review still required:")
        for item in result["manual_review_required"]:
            print(f"  - {item}")
    return 0 if result["passed"] else 1


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
