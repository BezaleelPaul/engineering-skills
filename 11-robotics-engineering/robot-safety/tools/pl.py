#!/usr/bin/env python3
"""Performance level (PL) estimate and comparison for a safety function.

Usage:
  pl.py risk --severity S2 --frequency F2 --avoidance P2
  pl.py achieved --category 3 --mttfd medium --dcavg medium
  pl.py check --required d --category 3 --mttfd medium --dcavg medium
  pl.py band --mttfd 25

Required PL comes from the ISO 13849-1 risk graph (S/F/P). Achieved PL is a
simplified lookup for Category, MTTFd band and DCavg. This is a design aid, not
a substitute for the standard: verify the table and the assumptions before a
safety case. Exits 1 when the achieved PL is below the required PL.
"""

from __future__ import annotations

import argparse
import json
import sys

LEVELS = ["a", "b", "c", "d", "e"]
RANK = {pl: i for i, pl in enumerate(LEVELS)}

# ISO 13849-1 risk graph: S (severity), F (frequency), P (avoidance).
RISK_GRAPH = {
    ("S1", "F1"): "a",
    ("S1", "F2"): "b",
    ("S2", "F1"): "c",
    ("S2", "F2", "P1"): "d",
    ("S2", "F2", "P2"): "e",
}

# Simplified ISO 13849-1 Figure 5: (category, DCavg) -> MTTFd band -> PL.
# None means the combination is not covered by the simplified graph.
ACHIEVED = {
    ("B", "none"): {"low": "a", "medium": "b", "high": None},
    ("1", "none"): {"low": "b", "medium": "c", "high": None},
    ("2", "low"): {"low": "b", "medium": "c", "high": "d"},
    ("2", "medium"): {"low": "c", "medium": "d", "high": "e"},
    ("3", "low"): {"low": "b", "medium": "c", "high": "d"},
    ("3", "medium"): {"low": "c", "medium": "d", "high": "e"},
    ("4", "high"): {"low": "c", "medium": "d", "high": "e"},
}

ALLOWED_DC = {
    "B": {"none"},
    "1": {"none"},
    "2": {"low", "medium"},
    "3": {"low", "medium"},
    "4": {"high"},
}


class PlError(ValueError):
    pass


def normalise_category(category: str) -> str:
    value = str(category).upper()
    if value not in ALLOWED_DC:
        raise PlError("category must be B, 1, 2, 3 or 4")
    return value


def required(severity: str, frequency: str, avoidance: str | None = None) -> dict:
    severity, frequency = severity.upper(), frequency.upper()
    key = (severity, frequency)
    if key == ("S2", "F2"):
        if avoidance is None:
            raise PlError("S2/F2 needs an avoidance parameter (P1 or P2)")
        key = (severity, frequency, avoidance.upper())
    try:
        pl = RISK_GRAPH[key]
    except KeyError as exc:
        raise PlError(f"no risk-graph entry for {key}") from exc
    return {"required_pl": pl}


def band(mttfd: float) -> str:
    if not 3 <= mttfd <= 100:
        raise PlError("MTTFd must be between 3 and 100 years for the simplified graph")
    if mttfd < 10:
        return "low"
    if mttfd < 30:
        return "medium"
    return "high"


def achieved(category: str, mttfd: str, dcavg: str) -> dict:
    category = normalise_category(category)
    mttfd, dcavg = mttfd.lower(), dcavg.lower()
    if mttfd not in {"low", "medium", "high"}:
        raise PlError("MTTFd band must be low, medium or high")
    if dcavg not in {"none", "low", "medium", "high"}:
        raise PlError("DCavg must be none, low, medium or high")
    if dcavg not in ALLOWED_DC[category]:
        raise PlError(
            f"category {category} allows DCavg {sorted(ALLOWED_DC[category])}")
    pl = ACHIEVED[(category, dcavg)][mttfd]
    if pl is None:
        raise PlError(
            f"category {category}, MTTFd {mttfd}, DCavg {dcavg} is not covered "
            "by the simplified graph; use the full method in the standard")
    return {"achieved_pl": pl, "category": category, "mttfd": mttfd,
            "dcavg": dcavg}


def check(required_pl: str, category: str, mttfd: str, dcavg: str) -> dict:
    required_pl = required_pl.lower()
    if required_pl not in RANK:
        raise PlError("required PL must be one of a..e")
    result = achieved(category, mttfd, dcavg)
    done = result["achieved_pl"]
    result.update({
        "required_pl": required_pl,
        "met": RANK[done] >= RANK[required_pl],
        "gap": max(0, RANK[required_pl] - RANK[done]),
    })
    return result


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="cmd", required=True)

    p = sub.add_parser("risk")
    p.add_argument("--severity", required=True)
    p.add_argument("--frequency", required=True)
    p.add_argument("--avoidance")
    p.add_argument("--json", action="store_true")

    p = sub.add_parser("achieved")
    p.add_argument("--category", required=True)
    p.add_argument("--mttfd", required=True)
    p.add_argument("--dcavg", required=True)
    p.add_argument("--json", action="store_true")

    p = sub.add_parser("check")
    p.add_argument("--required", required=True)
    p.add_argument("--category", required=True)
    p.add_argument("--mttfd", required=True)
    p.add_argument("--dcavg", required=True)
    p.add_argument("--json", action="store_true")

    p = sub.add_parser("band")
    p.add_argument("--mttfd", type=float, required=True)
    p.add_argument("--json", action="store_true")

    args = parser.parse_args(argv)

    try:
        if args.cmd == "risk":
            result = required(args.severity, args.frequency, args.avoidance)
            if args.json:
                print(json.dumps(result, indent=2))
                return 0
            print(f"required PL {result['required_pl']}")
            return 0
        if args.cmd == "band":
            print(json.dumps({"band": band(args.mttfd)}) if args.json
                  else band(args.mttfd))
            return 0
        if args.cmd == "achieved":
            result = achieved(args.category, args.mttfd, args.dcavg)
            if args.json:
                print(json.dumps(result, indent=2))
                return 0
            print(f"achieved PL {result['achieved_pl']}  "
                  f"(Cat {result['category']}, MTTFd {result['mttfd']}, "
                  f"DCavg {result['dcavg']})")
            return 0
        result = check(args.required, args.category, args.mttfd, args.dcavg)
    except PlError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    if args.json:
        print(json.dumps(result, indent=2))
        return 0 if result["met"] else 1
    print(f"required {result['required_pl']}  achieved {result['achieved_pl']}  "
          f"{'MET' if result['met'] else 'GAP of ' + str(result['gap']) + ' level(s)'}")
    return 0 if result["met"] else 1


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
