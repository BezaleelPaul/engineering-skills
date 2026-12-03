#!/usr/bin/env python3
"""Integer and counting primitives used in discrete reasoning.

Usage:
  discrete.py gcd 48 18
  discrete.py lcm 4 6
  discrete.py modpow 2 10 1000
  discrete.py modinv 3 11
  discrete.py binom 10 3
  discrete.py counts 5

All operations are exact integer arithmetic; no floating point.
"""

from __future__ import annotations

import argparse
import sys


class DiscreteError(ValueError):
    pass


def gcd(a: int, b: int) -> int:
    a, b = abs(a), abs(b)
    while b:
        a, b = b, a % b
    return a


def lcm(a: int, b: int) -> int:
    if a == 0 or b == 0:
        return 0
    return abs(a // gcd(a, b) * b)


def modpow(base: int, exponent: int, modulus: int) -> int:
    if modulus <= 0:
        raise DiscreteError("modulus must be positive")
    if exponent < 0:
        raise DiscreteError("negative exponents require modinv")
    return pow(base, exponent, modulus)


def extended_gcd(a: int, b: int) -> tuple[int, int, int]:
    old_r, r = a, b
    old_s, s = 1, 0
    old_t, t = 0, 1
    while r:
        q = old_r // r
        old_r, r = r, old_r - q * r
        old_s, s = s, old_s - q * s
        old_t, t = t, old_t - q * t
    return old_r, old_s, old_t


def modinv(a: int, modulus: int) -> int:
    if modulus <= 1:
        raise DiscreteError("modulus must be greater than 1")
    g, x, _ = extended_gcd(a, modulus)
    if g != 1:
        raise DiscreteError(f"{a} has no inverse modulo {modulus} (gcd={g})")
    return x % modulus


def binom(n: int, k: int) -> int:
    if n < 0 or k < 0:
        raise DiscreteError("n and k must be non-negative")
    if k > n:
        return 0
    k = min(k, n - k)
    result = 1
    for i in range(1, k + 1):
        result = result * (n - k + i) // i
    return result


def counts(n: int) -> dict:
    if n < 0 or n > 64:
        raise DiscreteError("n must be between 0 and 64")
    return {
        "subsets": 2 ** n,
        "permutations": 1 if n == 0 else __import__("math").factorial(n),
        "pairs": binom(n, 2),
        "functions_to_bits": 2 ** n,
    }


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="cmd", required=True)

    for name, args in (("gcd", ("a", "b")), ("lcm", ("a", "b"))):
        p = sub.add_parser(name)
        for arg in args:
            p.add_argument(arg, type=int)

    p = sub.add_parser("modpow")
    p.add_argument("base", type=int)
    p.add_argument("exponent", type=int)
    p.add_argument("modulus", type=int)

    p = sub.add_parser("modinv")
    p.add_argument("a", type=int)
    p.add_argument("modulus", type=int)

    p = sub.add_parser("binom")
    p.add_argument("n", type=int)
    p.add_argument("k", type=int)

    p = sub.add_parser("counts")
    p.add_argument("n", type=int)

    args = parser.parse_args(argv)
    try:
        if args.cmd == "gcd":
            print(gcd(args.a, args.b))
        elif args.cmd == "lcm":
            print(lcm(args.a, args.b))
        elif args.cmd == "modpow":
            print(modpow(args.base, args.exponent, args.modulus))
        elif args.cmd == "modinv":
            print(modinv(args.a, args.modulus))
        elif args.cmd == "binom":
            print(binom(args.n, args.k))
        else:
            for name, value in counts(args.n).items():
                print(f"{name:18} {value}")
        return 0
    except DiscreteError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
