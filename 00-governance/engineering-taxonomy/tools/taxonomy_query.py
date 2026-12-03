#!/usr/bin/env python3
"""Query the generated engineering taxonomy.

Usage:
  taxonomy_query.py search "power electronics"
  taxonomy_query.py show ee.power-electronics
  taxonomy_query.py path ee.power-electronics
  taxonomy_query.py next ee.circuit-fundamentals
  taxonomy_query.py stats
  taxonomy_query.py divisions
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
DATA = ROOT / "taxonomy" / "engineering-taxonomy.json"
LEVELS = ("basic", "intermediate", "advanced", "expert")


def load() -> dict:
    if not DATA.is_file():
        sys.exit(f"missing {DATA}; run scripts/generate.py")
    return json.loads(DATA.read_text(encoding="utf-8"))


def all_subdomains(data: dict):
    for div in data["divisions"]:
        for sub in div["subdomains"]:
            yield div, sub


def find(data: dict, sid: str):
    for div, sub in all_subdomains(data):
        if sub["id"] == sid:
            return div, sub
    return None, None


def cmd_search(data: dict, query: str) -> int:
    q = query.lower()
    hits = []
    for div, sub in all_subdomains(data):
        haystack = " ".join(
            [sub["id"], sub["title"], div["title"], *sub["levels"].values()]
        ).lower()
        if q in haystack:
            score = 3 * (q in sub["id"]) + 2 * (q in sub["title"].lower())
            hits.append((score, div, sub))
    hits.sort(key=lambda x: (-x[0], x[2]["id"]))
    if not hits:
        print(f"no match for {query!r}")
        return 1
    for _, div, sub in hits[:8]:
        print(f"{sub['id']}  [{div['division']:02d}] {sub['title']}")
        print(f"    L2: {sub['levels']['intermediate']}")
    return 0


def cmd_show(data: dict, sid: str) -> int:
    div, sub = find(data, sid)
    if not sub:
        print(f"unknown subdomain {sid!r}")
        return 1
    print(f"{sub['id']} — {sub['title']}")
    print(f"division: {div['division']:02d} {div['title']}\n")
    for lvl in LEVELS:
        print(f"[{LEVELS.index(lvl) + 1}] {lvl.title()}: {sub['levels'][lvl]}")
    print(f"\nprerequisites: {', '.join(sub['prerequisites']) or 'none'}")
    print("sources:")
    for src in sub["sources"]:
        print(f"  - {src['name']} ({src.get('kind', 'reference')})")
    return 0


def cmd_path(data: dict, sid: str) -> int:
    _, sub = find(data, sid)
    if not sub:
        print(f"unknown subdomain {sid!r}")
        return 1
    order: list[str] = []
    seen: set[str] = set()

    def visit(node: str) -> None:
        if node in seen:
            return
        seen.add(node)
        _, s = find(data, node)
        if s:
            for pre in s["prerequisites"]:
                visit(pre)
        order.append(node)

    visit(sid)
    print(f"prerequisite order for {sid}:")
    for i, node in enumerate(order, 1):
        _, s = find(data, node)
        print(f"  {i:2d}. {node}" + (f" — {s['title']}" if s else " (external)"))
    return 0


def cmd_next(data: dict, sid: str) -> int:
    dependants = [s for _, s in all_subdomains(data) if sid in s["prerequisites"]]
    if not dependants:
        print(f"nothing in the taxonomy depends on {sid}")
        return 0
    print(f"unlocked by {sid}:")
    for s in dependants:
        print(f"  - {s['id']} — {s['title']}")
    return 0


def cmd_stats(data: dict) -> int:
    st = data["stats"]
    for key, value in st.items():
        print(f"{key:22} {value}")
    return 0


def cmd_divisions(data: dict) -> int:
    for div in data["divisions"]:
        print(f"{div['division']:02d}  {div['slug']:28} {div['title']} ({len(div['subdomains'])})")
    return 0


def main(argv: list[str]) -> int:
    data = load()
    if not argv:
        print(__doc__)
        return 2
    cmd = argv[0]
    if cmd == "stats":
        return cmd_stats(data)
    if cmd == "divisions":
        return cmd_divisions(data)
    if len(argv) < 2:
        print(__doc__)
        return 2
    arg = " ".join(argv[1:])
    return {
        "search": cmd_search,
        "show": cmd_show,
        "path": cmd_path,
        "next": cmd_next,
    }.get(cmd, lambda *_: 2)(data, arg)


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
