#!/usr/bin/env python3
"""X-ray diffraction geometry: Bragg's law and cubic interplanar spacing.

Usage:
  xrd.py bragg --wavelength 1.5406 --two-theta 43.3
  xrd.py cubic --a 3.615 --hkl 111 --wavelength 1.5406
  xrd.py cubic --a 3.615 --hkl 111 --wavelength 1.5406 --json

Wavelength in angstroms, lattice parameter in angstroms, angles in degrees.
"""

from __future__ import annotations

import argparse
import json
import math
import sys


class XrdError(ValueError):
    pass


def d_from_bragg(wavelength: float, two_theta: float) -> float:
    if wavelength <= 0:
        raise XrdError("wavelength must be positive")
    if not 0 < two_theta < 180:
        raise XrdError("two-theta must be between 0 and 180 degrees")
    theta = math.radians(two_theta / 2)
    denominator = 2 * math.sin(theta)
    if denominator <= 0:
        raise XrdError("invalid scattering angle")
    return wavelength / denominator


def two_theta_from_d(wavelength: float, d: float) -> float:
    if wavelength <= 0 or d <= 0:
        raise XrdError("wavelength and d-spacing must be positive")
    ratio = wavelength / (2 * d)
    if ratio > 1:
        raise XrdError("no diffraction: wavelength/(2d) > 1")
    return 2 * math.degrees(math.asin(ratio))


def cubic_d(a: float, hkl: tuple[int, int, int]) -> float:
    if a <= 0:
        raise XrdError("lattice parameter must be positive")
    h, k, l = hkl
    n = h * h + k * k + l * l
    if n == 0:
        raise XrdError("hkl must not be 000")
    return a / math.sqrt(n)


def parse_hkl(text: str) -> tuple[int, int, int]:
    digits = text.replace(" ", "")
    if len(digits) != 3 or not digits.isdigit():
        raise XrdError(f"invalid hkl {text!r}; expected three digits, e.g. 111")
    return tuple(int(ch) for ch in digits)  # type: ignore[return-value]


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="cmd", required=True)

    p = sub.add_parser("bragg")
    p.add_argument("--wavelength", type=float, required=True)
    p.add_argument("--two-theta", dest="two_theta", type=float, required=True)
    p.add_argument("--json", action="store_true")

    p = sub.add_parser("cubic")
    p.add_argument("--a", type=float, required=True)
    p.add_argument("--hkl", required=True)
    p.add_argument("--wavelength", type=float, required=True)
    p.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)

    try:
        if args.cmd == "bragg":
            d = d_from_bragg(args.wavelength, args.two_theta)
            result = {"two_theta": args.two_theta, "wavelength": args.wavelength,
                      "d_spacing": d}
            if args.json:
                print(json.dumps(result, indent=2))
            else:
                print(f"d-spacing  {d:.6f} A")
            return 0
        hkl = parse_hkl(args.hkl)
        d = cubic_d(args.a, hkl)
        two_theta = two_theta_from_d(args.wavelength, d)
        result = {"a": args.a, "hkl": list(hkl), "d_spacing": d,
                  "two_theta": two_theta, "wavelength": args.wavelength}
        if args.json:
            print(json.dumps(result, indent=2))
        else:
            print(f"d-spacing  {d:.6f} A")
            print(f"2-theta    {two_theta:.4f} deg")
        return 0
    except XrdError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
