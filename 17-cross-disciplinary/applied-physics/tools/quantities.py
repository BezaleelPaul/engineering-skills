#!/usr/bin/env python3
"""Dimensional analysis and unit conversion for engineering estimates.

Usage:
  quantities.py dim "kg*m^2/s^2"
  quantities.py check "N*m" "J"          # exit 1 if dimensions differ
  quantities.py convert 1 eV J
  quantities.py units                     # list known units

Dimensions are tracked as exponents over the seven SI base quantities:
mass, length, time, current, temperature, amount, luminous intensity.
"""

from __future__ import annotations

import argparse
import math
import re
import sys

BASE = ["kg", "m", "s", "A", "K", "mol", "cd"]
ZERO = (0, 0, 0, 0, 0, 0, 0)


def dim(**kw) -> tuple:
    out = list(ZERO)
    names = {"kg": 0, "m": 1, "s": 2, "A": 3, "K": 4, "mol": 5, "cd": 6}
    for key, value in kw.items():
        out[names[key]] = value
    return tuple(out)


def add(a: tuple, b: tuple, sign: int = 1) -> tuple:
    return tuple(x + sign * y for x, y in zip(a, b))


def scale(a: tuple, n: int) -> tuple:
    return tuple(x * n for x in a)


# factor to SI, dimension
UNITS: dict[str, tuple[float, tuple]] = {
    # base
    "kg": (1.0, dim(kg=1)),
    "g": (1e-3, dim(kg=1)),
    "m": (1.0, dim(m=1)),
    "cm": (1e-2, dim(m=1)),
    "mm": (1e-3, dim(m=1)),
    "km": (1e3, dim(m=1)),
    "in": (0.0254, dim(m=1)),
    "ft": (0.3048, dim(m=1)),
    "mile": (1609.344, dim(m=1)),
    "s": (1.0, dim(s=1)),
    "ms": (1e-3, dim(s=1)),
    "us": (1e-6, dim(s=1)),
    "min": (60.0, dim(s=1)),
    "hour": (3600.0, dim(s=1)),
    "day": (86400.0, dim(s=1)),
    "A": (1.0, dim(A=1)),
    "K": (1.0, dim(K=1)),
    "mol": (1.0, dim(mol=1)),
    "cd": (1.0, dim(cd=1)),
    # derived
    "N": (1.0, dim(kg=1, m=1, s=-2)),
    "J": (1.0, dim(kg=1, m=2, s=-2)),
    "W": (1.0, dim(kg=1, m=2, s=-3)),
    "Pa": (1.0, dim(kg=1, m=-1, s=-2)),
    "Hz": (1.0, dim(s=-1)),
    "C": (1.0, dim(A=1, s=1)),
    "V": (1.0, dim(kg=1, m=2, s=-3, A=-1)),
    "ohm": (1.0, dim(kg=1, m=2, s=-3, A=-2)),
    "S": (1.0, dim(kg=-1, m=-2, s=3, A=2)),
    "F": (1.0, dim(kg=-1, m=-2, s=4, A=2)),
    "H": (1.0, dim(kg=1, m=2, s=-2, A=-2)),
    "Wb": (1.0, dim(kg=1, m=2, s=-2, A=-1)),
    "T": (1.0, dim(kg=1, s=-2, A=-1)),
    "bar": (1e5, dim(kg=1, m=-1, s=-2)),
    "atm": (101325.0, dim(kg=1, m=-1, s=-2)),
    "psi": (6894.757293168, dim(kg=1, m=-1, s=-2)),
    "mmHg": (133.322387415, dim(kg=1, m=-1, s=-2)),
    # energy and power (same dimensions, different scale)
    "eV": (1.602176634e-19, dim(kg=1, m=2, s=-2)),
    "cal": (4.184, dim(kg=1, m=2, s=-2)),
    "BTU": (1055.05585262, dim(kg=1, m=2, s=-2)),
    "kWh": (3.6e6, dim(kg=1, m=2, s=-2)),
    "hp": (745.6998715822702, dim(kg=1, m=2, s=-3)),
    # speed
    "mph": (0.44704, dim(m=1, s=-1)),
    "knot": (0.5144444444444445, dim(m=1, s=-1)),
    # volume and area
    "L": (1e-3, dim(m=3)),
    "acre": (4046.8564224, dim(m=2)),
    "tonne": (1000.0, dim(kg=1)),
    "lb": (0.45359237, dim(kg=1)),
}

TOKEN_RE = re.compile(r"^([A-Za-z]+)(?:\^(-?\d+))?$")


class UnitError(ValueError):
    pass


def parse(expr: str) -> tuple[float, tuple]:
    """Parse a compound unit like 'kg*m^2/s^2' into (factor, dimension)."""
    expr = expr.strip()
    if not expr:
        raise UnitError("empty unit expression")
    parts = re.split(r"([*/])", expr)
    if not parts[0]:
        raise UnitError(f"expression starts with an operator: {expr}")
    factor = 1.0
    dimension = ZERO
    sign = 1
    for part in parts:
        if part == "*":
            sign = 1
            continue
        if part == "/":
            sign = -1
            continue
        match = TOKEN_RE.match(part.strip())
        if not match:
            raise UnitError(f"cannot parse unit token: {part!r}")
        name, power = match.group(1), int(match.group(2) or 1)
        if name not in UNITS:
            raise UnitError(f"unknown unit: {name!r} (see `quantities.py units`)")
        unit_factor, unit_dim = UNITS[name]
        factor *= unit_factor ** (sign * power)
        dimension = add(dimension, scale(unit_dim, sign * power))
    return factor, dimension


def describe(dimension: tuple) -> str:
    names = []
    for base, exponent in zip(BASE, dimension):
        if exponent:
            names.append(base if exponent == 1 else f"{base}^{exponent}")
    return "*".join(names) or "dimensionless"


def verify(expr_a: str, expr_b: str) -> bool:
    return parse(expr_a)[1] == parse(expr_b)[1]


def convert(value: float, source: str, target: str) -> float:
    factor_a, dim_a = parse(source)
    factor_b, dim_b = parse(target)
    if dim_a != dim_b:
        raise UnitError(
            f"incompatible dimensions: {source} is {describe(dim_a)}, "
            f"{target} is {describe(dim_b)}")
    return value * factor_a / factor_b


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="cmd", required=True)

    p = sub.add_parser("dim", help="show the dimension of an expression")
    p.add_argument("expr")

    p = sub.add_parser("check", help="do two expressions have the same dimension?")
    p.add_argument("a")
    p.add_argument("b")

    p = sub.add_parser("convert", help="convert a value between compatible units")
    p.add_argument("value", type=float)
    p.add_argument("source")
    p.add_argument("target")

    sub.add_parser("units", help="list known units")

    args = parser.parse_args(argv)
    try:
        if args.cmd == "dim":
            factor, dimension = parse(args.expr)
            print(f"{describe(dimension)}  (factor {factor:g} to SI)")
            return 0
        if args.cmd == "check":
            _, dim_a = parse(args.a)
            _, dim_b = parse(args.b)
            ok = dim_a == dim_b
            print(f"{args.a} -> {describe(dim_a)}")
            print(f"{args.b} -> {describe(dim_b)}")
            print("MATCH" if ok else "MISMATCH")
            return 0 if ok else 1
        if args.cmd == "convert":
            result = convert(args.value, args.source, args.target)
            print(f"{args.value:g} {args.source} = {result:.10g} {args.target}")
            return 0
        for name in sorted(UNITS):
            _, dimension = UNITS[name]
            print(f"{name:8} {describe(dimension)}")
        return 0
    except UnitError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
