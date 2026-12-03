#!/usr/bin/env python3
"""Generate and verify scaffold entries for subdomains without an authored skill.

A scaffold is a *work order*, not a skill: it lives under `scaffolds/`, is never
linked into the agent catalog, and carries `status: scaffold`. When a real skill
claims the subdomain, the scaffold is removed on the next run.

Usage:
  python3 scripts/scaffold.py            # write/refresh scaffolds
  python3 scripts/scaffold.py --check    # fail on missing, stale or orphaned files
  python3 scripts/scaffold.py --list     # list uncovered subdomains
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
TAXONOMY = ROOT / "taxonomy" / "engineering-taxonomy.json"
SCAFFOLDS = ROOT / "scaffolds"
LEVELS = ("basic", "intermediate", "advanced", "expert")


class ScaffoldError(ValueError):
    pass


def authored_refs(root: Path = ROOT) -> set[str]:
    refs: set[str] = set()
    for meta_path in sorted(root.glob("*/*/metadata.yaml")):
        try:
            meta = yaml.safe_load(meta_path.read_text(encoding="utf-8")) or {}
        except yaml.YAMLError:
            continue
        refs.update(str(r).strip() for r in (meta.get("taxonomy_refs") or []) if str(r).strip())
    return refs


def load_taxonomy(path: Path = TAXONOMY) -> dict:
    if not path.is_file():
        raise ScaffoldError(f"missing {path}; run scripts/generate.py first")
    return json.loads(path.read_text(encoding="utf-8"))


def render(sub: dict, division: dict) -> str:
    sources = sub.get("sources") or []
    front = {
        "subdomain": sub["id"],
        "division": f"{division['division']:02d}",
        "division_title": division["title"],
        "title": sub["title"],
        "status": "scaffold",
        "prerequisites": sub["prerequisites"],
        "sources": sources,
    }
    body = [
        f"# {sub['title']} (`{sub['id']}`) — scaffold",
        "",
        "This subdomain is mapped but has **no executable skill yet**. This file is a",
        "work order, not a capability claim. It is excluded from the agent catalog and",
        "from verified coverage.",
        "",
        "## Competencies (from the taxonomy)",
        "",
    ]
    for i, level in enumerate(LEVELS, 1):
        body.append(f"- **L{i} {level.title()}** — {sub['levels'][level]}")
    body += [
        "",
        "## Prerequisites",
        "",
        ("- " + "\n- ".join(f"`{p}`" for p in sub["prerequisites"])) if sub["prerequisites"]
        else "None; this is a foundational subdomain.",
        "",
        "## Promotion checklist",
        "",
        "Replace this scaffold with a real skill, in this order:",
        "",
        "1. Create `" + f"{division['division']:02d}-{division['slug']}/<skill-name>/" + "`.",
        "2. Write `SKILL.md` with all 12 sections and `metadata.yaml` with",
        f"   `taxonomy_refs: [{sub['id']}]` and `status: draft`.",
        "3. Ship at least one runnable tool and a test that fails on a plausible mistake.",
        "4. Validate: `python3 00-governance/engineering-skill-standard/tools/validate_skill.py <dir>`.",
        "5. Score: `python3 00-governance/engineering-skill-quality-assurance/tools/score_skill.py <dir>`.",
        "6. Run `python3 scripts/scaffold.py`; this file disappears when the claim lands.",
        "",
        "## Sources",
        "",
    ]
    for src in sources:
        kind = src.get("kind", "reference")
        url = src.get("url")
        body.append(f"- {src['name']} ({kind})" + (f" — {url}" if url else ""))
    body += [
        "",
        "## Why the scaffold exists",
        "",
        "Coverage is measured two ways: *represented* (mapped by the taxonomy) and",
        "*executable* (backed by a validated skill). This file makes the gap explicit",
        "without pretending it is closed.",
        "",
    ]
    return "---\n" + yaml.safe_dump(front, sort_keys=False).strip() + "\n---\n\n" + "\n".join(body)


def build(taxonomy: dict, authored: set[str]) -> dict[str, str]:
    files: dict[str, str] = {}
    for division in taxonomy["divisions"]:
        for sub in division["subdomains"]:
            if sub["id"] in authored:
                continue
            files[f"{sub['id']}.md"] = render(sub, division)
    return files


def check(root: Path = ROOT) -> list[str]:
    taxonomy = load_taxonomy(root / "taxonomy" / "engineering-taxonomy.json")
    expected = build(taxonomy, authored_refs(root))
    scaffold_dir = root / "scaffolds"
    existing = {p.name: p for p in scaffold_dir.glob("*.md")} if scaffold_dir.is_dir() else {}

    problems: list[str] = []
    for name, content in expected.items():
        path = existing.get(name)
        if path is None:
            problems.append(f"missing scaffold: {name}")
        elif path.read_text(encoding="utf-8") != content:
            problems.append(f"stale scaffold: {name}")
    for name in sorted(set(existing) - set(expected)):
        problems.append(f"orphaned scaffold (subdomain is covered or unknown): {name}")
    return problems


def write(root: Path = ROOT) -> dict[str, int]:
    taxonomy = load_taxonomy(root / "taxonomy" / "engineering-taxonomy.json")
    authored = authored_refs(root)
    expected = build(taxonomy, authored)
    scaffold_dir = root / "scaffolds"
    scaffold_dir.mkdir(exist_ok=True)

    written = 0
    for name, content in expected.items():
        path = scaffold_dir / name
        if not path.is_file() or path.read_text(encoding="utf-8") != content:
            path.write_text(content, encoding="utf-8")
            written += 1
    removed = 0
    for path in scaffold_dir.glob("*.md"):
        if path.name not in expected:
            path.unlink()
            removed += 1

    total = sum(len(d["subdomains"]) for d in taxonomy["divisions"])
    return {
        "subdomains": total,
        "authored": len(authored),
        "scaffolded": len(expected),
        "written": written,
        "removed": removed,
    }


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true")
    parser.add_argument("--list", action="store_true")
    args = parser.parse_args(argv)

    try:
        if args.check:
            problems = check(ROOT)
            for problem in problems:
                print(f"FAIL: {problem}", file=sys.stderr)
            print(f"{'FAIL' if problems else 'OK'}: {len(problems)} scaffold problem(s)")
            return 1 if problems else 0
        if args.list:
            taxonomy = load_taxonomy()
            authored = authored_refs()
            for division in taxonomy["divisions"]:
                for sub in division["subdomains"]:
                    if sub["id"] not in authored:
                        print(f"{division['division']:02d}  {sub['id']:34} {sub['title']}")
            return 0
        stats = write(ROOT)
    except ScaffoldError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    print(f"subdomains {stats['subdomains']}  authored {stats['authored']}  "
          f"scaffolded {stats['scaffolded']}  "
          f"(written {stats['written']}, removed {stats['removed']})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
