#!/usr/bin/env python3
"""Relational normalisation: closures, candidate keys, 3NF and BCNF.

Usage:
  normalize.py analyze --attrs "A,B,C,D" --fd "A->B,B->C"
  normalize.py analyze --attrs "A,B,C" --fd "A->B,A->C" --json

Functional dependencies are written X->Y with comma-separated attributes on each
side, separated by semicolons: "A,B->C;C->B". A relation is in BCNF when every non-trivial determinant is a superkey; in
3NF when every non-trivial determinant is a superkey or every dependent attribute
is prime.
"""

from __future__ import annotations

import argparse
import itertools
import json
import sys


class NormalizeError(ValueError):
    pass


def parse_attrs(text: str) -> list[str]:
    attrs = [a.strip() for a in text.split(",") if a.strip()]
    if not attrs:
        raise NormalizeError("attribute list is empty")
    if len(set(attrs)) != len(attrs):
        raise NormalizeError("attributes must be unique")
    return attrs


def parse_fds(text: str, attrs: list[str]) -> list[tuple[frozenset[str], frozenset[str]]]:
    known = set(attrs)
    fds = []
    for chunk in text.split(";"):
        chunk = chunk.strip()
        if not chunk:
            continue
        if "->" not in chunk:
            raise NormalizeError(f"dependency {chunk!r} is missing '->'")
        left, right = chunk.split("->")
        lhs = frozenset(a.strip() for a in left.split(",") if a.strip())
        rhs = frozenset(a.strip() for a in right.split(",") if a.strip())
        if not lhs or not rhs:
            raise NormalizeError(f"dependency {chunk!r} has an empty side")
        unknown = (lhs | rhs) - known
        if unknown:
            raise NormalizeError(f"unknown attributes in {chunk!r}: {sorted(unknown)}")
        fds.append((lhs, rhs))
    if not fds:
        raise NormalizeError("provide at least one functional dependency")
    return fds


def closure(start: frozenset[str],
            fds: list[tuple[frozenset[str], frozenset[str]]]) -> frozenset[str]:
    result = set(start)
    changed = True
    while changed:
        changed = False
        for lhs, rhs in fds:
            if lhs <= result and not rhs <= result:
                result |= rhs
                changed = True
    return frozenset(result)


def candidate_keys(attrs: list[str],
                   fds: list[tuple[frozenset[str], frozenset[str]]]) -> list[frozenset[str]]:
    if len(attrs) > 12:
        raise NormalizeError("at most 12 attributes are supported")
    all_attrs = frozenset(attrs)
    keys: list[frozenset[str]] = []
    for size in range(1, len(attrs) + 1):
        for combo in itertools.combinations(attrs, size):
            candidate = frozenset(combo)
            if any(key <= candidate for key in keys):
                continue
            if closure(candidate, fds) == all_attrs:
                keys.append(candidate)
    if not keys:
        raise NormalizeError("no candidate key found; the dependency set is inconsistent")
    return sorted(keys, key=lambda k: (len(k), sorted(k)))


def analyze(attrs: list[str],
            fds: list[tuple[frozenset[str], frozenset[str]]]) -> dict:
    keys = candidate_keys(attrs, fds)
    prime = set().union(*keys)
    bcnf_violations = []
    third_violations = []
    for lhs, rhs in fds:
        if rhs <= lhs:
            continue
        lhs_super = closure(lhs, fds) == frozenset(attrs)
        if not lhs_super:
            bcnf_violations.append({"lhs": sorted(lhs), "rhs": sorted(rhs)})
            if not (rhs - lhs) <= prime:
                third_violations.append({"lhs": sorted(lhs), "rhs": sorted(rhs)})
    return {
        "attributes": attrs,
        "candidate_keys": [sorted(k) for k in keys],
        "prime_attributes": sorted(prime),
        "bcnf": not bcnf_violations,
        "third_normal_form": not third_violations,
        "bcnf_violations": bcnf_violations,
        "third_normal_form_violations": third_violations,
    }


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("analyze")
    p.add_argument("--attrs", required=True)
    p.add_argument("--fd", required=True)
    p.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)

    try:
        attrs = parse_attrs(args.attrs)
        fds = parse_fds(args.fd, attrs)
        result = analyze(attrs, fds)
    except NormalizeError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    if args.json:
        print(json.dumps(result, indent=2))
        return 0
    keys = ", ".join("(" + "".join(k) + ")" for k in result["candidate_keys"])
    print(f"candidate keys {keys}")
    print(f"prime attributes {''.join(result['prime_attributes']) or '-'}")
    print(f"3NF {result['third_normal_form']}  BCNF {result['bcnf']}")
    for v in result["bcnf_violations"]:
        print(f"  BCNF: {''.join(v['lhs'])} -> {''.join(v['rhs'])}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
