#!/usr/bin/env python3
"""Validate one skill against ESR Standard v1.

Usage: validate_skill.py <skill-dir>
Exit 0 on pass, 1 on failure. Dependency-free (stdlib only).
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

REQUIRED_DIRS = (
    "fundamentals",
    "procedures",
    "examples",
    "tools",
    "references",
    "tests",
    "benchmarks",
)
REQUIRED_META = (
    "name",
    "version",
    "level",
    "division",
    "status",
    "license",
    "sources",
    "last_reviewed",
)
VALID_STATUS = {"draft", "active", "deprecated"}
VALID_LEVELS = {1, 2, 3, 4}
SECTION_RE = re.compile(r"^#\s+(\d{1,2})\.\s+\S", re.MULTILINE)


def parse_frontmatter(text: str) -> dict:
    if not text.startswith("---"):
        raise ValueError("SKILL.md must start with YAML front matter (---)")
    end = text.find("\n---", 3)
    if end == -1:
        raise ValueError("front matter is not closed with ---")
    block = text[3:end].strip().splitlines()
    data = {}
    for line in block:
        if ":" not in line:
            continue
        key, _, value = line.partition(":")
        data[key.strip()] = value.strip().strip("'\"")
    return data


def parse_metadata(path: Path) -> dict:
    """Minimal YAML subset: top-level scalars and a sources list."""
    data: dict = {"sources": []}
    current_list = None
    for raw in path.read_text(encoding="utf-8").splitlines():
        if not raw.strip() or raw.lstrip().startswith("#"):
            continue
        if raw.startswith("  - "):
            if current_list is not None:
                data[current_list].append(raw[4:].strip())
            continue
        if raw.startswith("    ") and current_list is not None and data[current_list]:
            continue
        if ":" in raw and not raw.startswith(" "):
            key, _, value = raw.partition(":")
            key, value = key.strip(), value.strip()
            if value == "":
                data[key] = []
                current_list = key
            else:
                data[key] = value.strip("'\"")
                current_list = None
    return data


def validate(skill_dir: Path) -> list[str]:
    errors: list[str] = []
    skill_md = skill_dir / "SKILL.md"
    meta_path = skill_dir / "metadata.yaml"

    if not skill_md.is_file():
        return [f"{skill_dir}: missing SKILL.md"]
    if not meta_path.is_file():
        errors.append(f"{skill_dir}: missing metadata.yaml")

    text = skill_md.read_text(encoding="utf-8")
    try:
        fm = parse_frontmatter(text)
    except ValueError as exc:
        return [f"{skill_dir}: {exc}"]

    if not fm.get("name"):
        errors.append("SKILL.md: front matter is missing 'name'")
    elif fm["name"] != skill_dir.name:
        errors.append(
            f"SKILL.md: name '{fm['name']}' does not match directory '{skill_dir.name}'"
        )
    if len(fm.get("description", "")) < 40:
        errors.append("SKILL.md: 'description' must be at least 40 characters (capability + trigger)")

    sections = {int(m) for m in SECTION_RE.findall(text)}
    missing = sorted(set(range(1, 13)) - sections)
    if missing:
        errors.append(f"SKILL.md: missing required sections {missing}")
    for number in sorted(sections):
        match = re.search(rf"^#\s+{number}\.\s+(.+)$", text, re.MULTILINE)
        if match and number <= 12:
            body = text[match.end():]
            nxt = re.search(r"^#\s+\d{1,2}\.\s+", body, re.MULTILINE)
            content = body[: nxt.start()] if nxt else body
            if len(content.strip()) < 60:
                errors.append(f"SKILL.md: section {number} is too short to be useful")

    for name in REQUIRED_DIRS:
        if not (skill_dir / name).is_dir():
            errors.append(f"missing required directory '{name}/'")

    if meta_path.is_file():
        meta = parse_metadata(meta_path)
        for key in REQUIRED_META:
            if key not in meta or meta[key] in ("", []):
                errors.append(f"metadata.yaml: missing '{key}'")
        if meta.get("name") and meta["name"] != skill_dir.name:
            errors.append("metadata.yaml: 'name' does not match directory")
        try:
            if int(meta.get("level", 0)) not in VALID_LEVELS:
                errors.append("metadata.yaml: 'level' must be 1, 2, 3 or 4")
        except (TypeError, ValueError):
            errors.append("metadata.yaml: 'level' must be an integer")
        if meta.get("status") not in VALID_STATUS:
            errors.append("metadata.yaml: 'status' must be draft, active or deprecated")
        if not meta.get("sources"):
            errors.append("metadata.yaml: at least one source is required")
        if meta.get("status") == "active" and not meta.get("validated_by"):
            errors.append("metadata.yaml: active skills need 'validated_by'")

    return errors


def main(argv: list[str]) -> int:
    if len(argv) != 1:
        print("usage: validate_skill.py <skill-dir>", file=sys.stderr)
        return 2
    path = Path(argv[0]).resolve()
    if not path.is_dir():
        print(f"FAIL: {path} is not a directory", file=sys.stderr)
        return 2
    errors = validate(path)
    if errors:
        for err in errors:
            print(f"FAIL: {err}", file=sys.stderr)
        return 1
    print(f"OK: {path.name} passes ESR Standard v1")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
