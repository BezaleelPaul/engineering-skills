#!/usr/bin/env python3
"""Query the flat competency inventory.

Usage:
  inventory.py                      # summary
  inventory.py --division 07        # all rows for a division
  inventory.py --level 2            # all intermediate competencies
  inventory.py --subdomain ee.power-electronics
  inventory.py --search "safety"
"""
from __future__ import annotations

import argparse
import csv
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CSV = ROOT / "taxonomy" / "inventory.csv"
LEVELS = {"1": "basic", "2": "intermediate", "3": "advanced", "4": "expert"}


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--division")
    parser.add_argument("--level", choices=list(LEVELS))
    parser.add_argument("--subdomain")
    parser.add_argument("--search")
    args = parser.parse_args()

    if not CSV.is_file():
        sys.exit(f"missing {CSV}; run scripts/generate.py")
    rows = list(csv.DictReader(CSV.open(encoding="utf-8")))

    if args.division:
        rows = [r for r in rows if r["division"] == args.division.zfill(2)]
    if args.level:
        rows = [r for r in rows if r["level"] == LEVELS[args.level]]
    if args.subdomain:
        rows = [r for r in rows if r["subdomain_id"] == args.subdomain]
    if args.search:
        needle = args.search.lower()
        rows = [r for r in rows if needle in (r["competency"] + " " + r["subdomain"]).lower()]

    if not any(vars(args).values()):
        print(f"{len(rows)} graded competencies across {len({r['subdomain_id'] for r in rows})} subdomains")
        for div in sorted({r["division"] for r in rows}):
            subset = [r for r in rows if r["division"] == div]
            print(f"  {div}  {subset[0]['division_slug']:30} {len(subset) // 4} subdomains")
        return 0

    for row in rows:
        print(f"[{row['division']}] {row['subdomain_id']:34} {row['level']:12} {row['competency']}")
    print(f"\n{len(rows)} row(s)")
    return 0 if rows else 1


if __name__ == "__main__":
    raise SystemExit(main())
