#!/usr/bin/env python3
"""Repository-wide validation: taxonomy + every skill at <division>/<skill>/.

Usage: validate_repo.py
Exit 0 only when the taxonomy validates and every skill passes Standard v1 plus
the provenance audit.
"""
from __future__ import annotations

import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def run(cmd: list[str]) -> int:
    return subprocess.run(cmd, cwd=ROOT).returncode


def main() -> int:
    failures = 0

    print("== taxonomy ==")
    if run([sys.executable, "scripts/generate.py", "--check"]) != 0:
        failures += 1

    print("\n== division docs in sync ==")
    result = subprocess.run(
        [sys.executable, "scripts/generate.py"],
        cwd=ROOT,
        capture_output=True,
        text=True,
    )
    if result.returncode != 0:
        print(result.stderr)
        failures += 1
    else:
        dirty = subprocess.run(
            ["git", "status", "--porcelain", "docs", "taxonomy"],
            cwd=ROOT,
            capture_output=True,
            text=True,
        ).stdout.strip()
        if dirty:
            print("generated files are stale; run scripts/generate.py and commit:")
            print(dirty)
            failures += 1
        else:
            print("up to date")

    skills = sorted(p.parent for p in ROOT.glob("*/*/SKILL.md"))
    print(f"\n== skills ({len(skills)}) ==")
    validator = ROOT / "00-governance/engineering-skill-standard/tools/validate_skill.py"
    auditor = ROOT / "00-governance/engineering-attribution/tools/check_sources.py"
    for skill in skills:
        rel = skill.relative_to(ROOT)
        if run([sys.executable, str(validator), str(rel)]) != 0:
            failures += 1
        if run([sys.executable, str(auditor), str(rel)]) != 0:
            failures += 1

    print(f"\n{'FAIL' if failures else 'PASS'}: {failures} failure(s)")
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
