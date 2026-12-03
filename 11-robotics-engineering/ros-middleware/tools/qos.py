#!/usr/bin/env python3
"""ROS 2 QoS compatibility check between a publisher and a subscriber.

Usage:
  qos.py check --pub-reliability reliable --sub-reliability best_effort
  qos.py check --pub-durability volatile --sub-durability transient_local
  qos.py check --pub-deadline 100 --sub-deadline 50
  qos.py check --pub-liveliness automatic --sub-liveliness manual_by_node
  qos.py check --json

A DDS pair is compatible when the publisher's offer is at least as strong as the
subscriber's request. Incompatible pairs connect silently and deliver nothing,
which is the failure this check exists to catch. Exits 1 when incompatible.
"""

from __future__ import annotations

import argparse
import json
import sys

RELIABILITY = {"best_effort": 0, "reliable": 1}
DURABILITY = {"volatile": 0, "transient_local": 1}
LIVELINESS = {"automatic": 0, "manual_by_node": 1, "manual_by_topic": 2}


class QosError(ValueError):
    pass


def check(pub_reliability: str = "reliable", sub_reliability: str = "reliable",
          pub_durability: str = "volatile", sub_durability: str = "volatile",
          pub_deadline: float | None = None,
          sub_deadline: float | None = None,
          pub_liveliness: str = "automatic", sub_liveliness: str = "automatic",
          pub_lease: float | None = None,
          sub_lease: float | None = None) -> dict:
    for name, value, table in (
        ("pub reliability", pub_reliability, RELIABILITY),
        ("sub reliability", sub_reliability, RELIABILITY),
        ("pub durability", pub_durability, DURABILITY),
        ("sub durability", sub_durability, DURABILITY),
        ("pub liveliness", pub_liveliness, LIVELINESS),
        ("sub liveliness", sub_liveliness, LIVELINESS),
    ):
        if value not in table:
            raise QosError(f"{name} must be one of {sorted(table)}")

    reasons = []

    if RELIABILITY[pub_reliability] < RELIABILITY[sub_reliability]:
        reasons.append(
            f"publisher offers {pub_reliability} but subscriber requests "
            f"{sub_reliability}")

    if DURABILITY[pub_durability] < DURABILITY[sub_durability]:
        reasons.append(
            f"publisher offers {pub_durability} durability but subscriber "
            f"requests {sub_durability}")

    if sub_deadline is not None:
        if pub_deadline is None:
            reasons.append("subscriber requests a deadline but publisher offers none")
        elif pub_deadline > sub_deadline:
            reasons.append(
                f"publisher deadline {pub_deadline:g} exceeds subscriber "
                f"deadline {sub_deadline:g}")

    if LIVELINESS[pub_liveliness] < LIVELINESS[sub_liveliness]:
        reasons.append(
            f"publisher liveliness {pub_liveliness} is weaker than requested "
            f"{sub_liveliness}")

    if sub_lease is not None:
        if pub_lease is None:
            reasons.append("subscriber requests a lease but publisher offers none")
        elif pub_lease > sub_lease:
            reasons.append(
                f"publisher lease {pub_lease:g} exceeds subscriber lease "
                f"{sub_lease:g}")

    return {"compatible": not reasons, "reasons": reasons}


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("check")
    p.add_argument("--pub-reliability", default="reliable")
    p.add_argument("--sub-reliability", default="reliable")
    p.add_argument("--pub-durability", default="volatile")
    p.add_argument("--sub-durability", default="volatile")
    p.add_argument("--pub-deadline", type=float)
    p.add_argument("--sub-deadline", type=float)
    p.add_argument("--pub-liveliness", default="automatic")
    p.add_argument("--sub-liveliness", default="automatic")
    p.add_argument("--pub-lease", type=float)
    p.add_argument("--sub-lease", type=float)
    p.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)

    try:
        result = check(args.pub_reliability, args.sub_reliability,
                       args.pub_durability, args.sub_durability,
                       args.pub_deadline, args.sub_deadline,
                       args.pub_liveliness, args.sub_liveliness,
                       args.pub_lease, args.sub_lease)
    except QosError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    if args.json:
        print(json.dumps(result, indent=2))
        return 0 if result["compatible"] else 1
    if result["compatible"]:
        print("compatible")
        return 0
    print("incompatible")
    for reason in result["reasons"]:
        print(f"  - {reason}")
    return 1


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
