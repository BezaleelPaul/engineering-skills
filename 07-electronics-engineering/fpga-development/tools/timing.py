#!/usr/bin/env python3
"""Static timing: setup/hold slack and maximum clock frequency.

Usage:
  timing.py analyze --period 10 --tco 1 --tcomb 4 --tsu 1 --thold 0.5
  timing.py analyze --period 6 --tco 1 --tcomb 4 --tsu 1 --skew 0.2 --jitter 0.1
  timing.py analyze --period 10 --tco 1 --tcomb 4 --tcomb-min 2 --tsu 1 --thold 0.5

All values in nanoseconds unless --unit is given. Skew is capture edge minus
launch edge, so positive skew relaxes setup and tightens hold.

setup slack = period + skew − tco − tcomb − tsu − jitter
hold  slack = tco + tcomb_min − thold − skew
fmax        = 1 / (tco + tcomb + tsu + jitter − skew)
"""

from __future__ import annotations

import argparse
import json
import sys


class TimingError(ValueError):
    pass


def analyze(period: float, tco: float, tcomb: float, tsu: float,
            thold: float = 0.0, tcomb_min: float | None = None,
            skew: float = 0.0, jitter: float = 0.0) -> dict:
    if period <= 0:
        raise TimingError("period must be positive")
    if tco < 0 or tcomb < 0 or tsu < 0 or thold < 0 or jitter < 0:
        raise TimingError("delays must be non-negative")
    data_path = tco + tcomb + tsu + jitter - skew
    if data_path <= 0:
        raise TimingError("data path is non-positive; check skew and delays")
    setup_slack = period - data_path
    min_comb = tcomb if tcomb_min is None else tcomb_min
    hold_slack = tco + min_comb - thold - skew
    return {
        "period": period,
        "setup_slack": setup_slack,
        "hold_slack": hold_slack,
        "meets_setup": setup_slack >= 0,
        "meets_hold": hold_slack >= 0,
        "fmax_ghz": 1.0 / data_path,
        "data_path": data_path,
    }


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("analyze")
    p.add_argument("--period", type=float, required=True)
    p.add_argument("--tco", type=float, required=True)
    p.add_argument("--tcomb", type=float, required=True)
    p.add_argument("--tcomb-min", type=float)
    p.add_argument("--tsu", type=float, required=True)
    p.add_argument("--thold", type=float, default=0.0)
    p.add_argument("--skew", type=float, default=0.0)
    p.add_argument("--jitter", type=float, default=0.0)
    p.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)

    try:
        result = analyze(args.period, args.tco, args.tcomb, args.tsu,
                         args.thold, args.tcomb_min, args.skew, args.jitter)
    except TimingError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    if args.json:
        print(json.dumps(result, indent=2))
        return 0 if result["meets_setup"] and result["meets_hold"] else 1
    print(f"setup slack {result['setup_slack']:+.3f}  "
          f"{'MET' if result['meets_setup'] else 'VIOLATED'}")
    print(f"hold slack  {result['hold_slack']:+.3f}  "
          f"{'MET' if result['meets_hold'] else 'VIOLATED'}")
    print(f"fmax        {result['fmax_ghz']:.3f} GHz")
    return 0 if result["meets_setup"] and result["meets_hold"] else 1


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
