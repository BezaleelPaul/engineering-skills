#!/usr/bin/env python3
"""Process safety: LOPA mitigated frequency and SIL from PFD.

Usage:
  psafety.py lopa --initiating 0.1 --ipf "0.01,0.1" --target 1e-5
  psafety.py sil --pfd 0.005

LOPA: mitigated frequency = initiating frequency × product of independent
protection layer PFDs. The scenario meets the target when the result is at or
below it. SIL bands from PFD: SIL1 1e-1–1e-2, SIL2 1e-2–1e-3, SIL3 1e-3–1e-4,
SIL4 1e-4–1e-5.
"""

from __future__ import annotations

import argparse
import json
import math
import sys


class SafetyError(ValueError):
    pass


def lopa(initiating: float, ipfs: list[float], target: float) -> dict:
    if initiating <= 0 or target <= 0:
        raise SafetyError("frequencies must be positive")
    if not ipfs:
        raise SafetyError("provide at least one protection layer")
    if any(not 0 < p <= 1 for p in ipfs):
        raise SafetyError("PFDs must be in (0, 1]")
    mitigated = initiating
    for pfd in ipfs:
        mitigated *= pfd
    return {"mitigated": mitigated, "target": target,
            "meets": mitigated <= target,
            "gap_factor": mitigated / target,
            "layers": len(ipfs)}


def sil(pfd: float) -> dict:
    if not 0 < pfd <= 1:
        raise SafetyError("PFD must be in (0, 1]")
    if pfd > 1e-1:
        level = "none"
    elif pfd > 1e-2:
        level = "SIL1"
    elif pfd > 1e-3:
        level = "SIL2"
    elif pfd > 1e-4:
        level = "SIL3"
    elif pfd > 1e-5:
        level = "SIL4"
    else:
        level = "beyond SIL4"
    return {"sil": level, "pfd": pfd,
            "risk_reduction": f"1:{1 / pfd:.0f}"}


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="cmd", required=True)

    p = sub.add_parser("lopa")
    p.add_argument("--initiating", type=float, required=True)
    p.add_argument("--ipf", required=True)
    p.add_argument("--target", type=float, required=True)
    p.add_argument("--json", action="store_true")

    p = sub.add_parser("sil")
    p.add_argument("--pfd", type=float, required=True)
    p.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)

    try:
        if args.cmd == "lopa":
            ipfs = [float(x) for x in args.ipf.split(",") if x.strip()]
            result = lopa(args.initiating, ipfs, args.target)
            if args.json:
                print(json.dumps(result, indent=2))
                return 0 if result["meets"] else 1
            print(f"mitigated {result['mitigated']:.2e}  "
                  f"target {result['target']:.2e}  "
                  f"{'meets' if result['meets'] else 'GAP ×' + format(result['gap_factor'], '.0f')}")
            return 0 if result["meets"] else 1
        result = sil(args.pfd)
    except (SafetyError, ValueError) as exc:
        print(f"error: {exc}" if isinstance(exc, SafetyError)
              else f"error: invalid PFD list", file=sys.stderr)
        return 2

    if args.json:
        print(json.dumps(result, indent=2))
        return 0
    print(f"{result['sil']}  PFD {result['pfd']:.1e}  "
          f"RRF {result['risk_reduction']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
