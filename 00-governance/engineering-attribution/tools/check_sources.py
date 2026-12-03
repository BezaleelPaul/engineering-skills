#!/usr/bin/env python3
"""Audit a skill's provenance: every source needs name, kind and licence.

Usage: check_sources.py <skill-dir>
Exit 0 if the provenance block is usable, 1 otherwise.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

# Licences that create obligations when mixed into a CC-BY/MIT repository.
COPYLEFT = {"GPL-2.0", "GPL-3.0", "AGPL-3.0", "LGPL-2.1", "LGPL-3.0", "MPL-2.0"}
NONCOMMERCIAL = {"CC-BY-NC-4.0", "CC-BY-NC-SA-4.0", "CC-BY-NC-ND-4.0"}


def source_blocks(text: str) -> list[dict]:
    blocks: list[dict] = []
    current: dict | None = None
    in_sources = False
    for raw in text.splitlines():
        if re.match(r"^sources:\s*$", raw):
            in_sources = True
            continue
        if in_sources and raw and not raw.startswith(" "):
            in_sources = False
        if not in_sources:
            continue
        m = re.match(r"^\s+-\s+name:\s*(.+)$", raw)
        if m:
            current = {"name": m.group(1).strip().strip('"\'')}
            blocks.append(current)
            continue
        m = re.match(r"^\s+(kind|url|license|used_for):\s*(.+)$", raw)
        if m and current is not None:
            current[m.group(1)] = m.group(2).strip().strip('"\'')
    return blocks


def audit(skill: Path) -> tuple[list[str], list[str]]:
    errors: list[str] = []
    warnings: list[str] = []
    meta_path = skill / "metadata.yaml"
    if not meta_path.is_file():
        return [f"{skill}: missing metadata.yaml"], []
    blocks = source_blocks(meta_path.read_text(encoding="utf-8"))
    if len(blocks) < 2:
        errors.append(f"{skill}: expected at least 2 sources, found {len(blocks)}")
    for src in blocks:
        label = src.get("name", "<unnamed>")
        if not src.get("kind"):
            errors.append(f"{skill}: source '{label}' has no kind")
        licence = src.get("license")
        if not licence:
            errors.append(f"{skill}: source '{label}' has no license (use 'unknown' if unverified)")
            continue
        if licence == "unknown":
            warnings.append(f"{skill}: source '{label}' licence is unverified")
        if licence in COPYLEFT:
            warnings.append(f"{skill}: source '{label}' is {licence} (copyleft) — reimplement, do not copy")
        if licence in NONCOMMERCIAL:
            warnings.append(f"{skill}: source '{label}' is non-commercial — commercial use blocked")

    # URLs in SKILL.md that do not appear in the provenance block
    md = (skill / "SKILL.md")
    if md.is_file():
        urls = set(re.findall(r"https?://[^\s)>\]]+", md.read_text(encoding="utf-8")))
        declared = {s.get("url", "").rstrip("/") for s in blocks}
        for url in sorted(urls):
            if url.rstrip("/") not in declared:
                warnings.append(f"{skill}: URL not in metadata sources: {url}")
    return errors, warnings


def main(argv: list[str]) -> int:
    if len(argv) != 1:
        print("usage: check_sources.py <skill-dir>", file=sys.stderr)
        return 2
    errors, warnings = audit(Path(argv[0]).resolve())
    for warn in warnings:
        print(f"WARN: {warn}")
    for err in errors:
        print(f"FAIL: {err}", file=sys.stderr)
    if errors:
        return 1
    print("OK: provenance block is complete")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
