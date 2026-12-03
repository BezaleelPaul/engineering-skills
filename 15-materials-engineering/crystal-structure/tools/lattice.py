#!/usr/bin/env python3
"""Crystal structure geometry: lattice parameter, packing factor, density.

Usage:
  lattice.py analyse --structure fcc --radius 0.128 --weight 63.55
  lattice.py analyse --structure bcc --radius 0.124 --weight 55.85 --json

Radius is in nanometres, atomic weight in g/mol. HCP uses the ideal c/a ratio
(1.633) and reports it explicitly.
"""

from __future__ import annotations

import argparse
import json
import math
import sys

AVOGADRO = 6.02214076e23
STRUCTURES = {
    "sc": {"atoms": 1, "coordination": 6, "apf": math.pi / 6},
    "bcc": {"atoms": 2, "coordination": 8, "apf": math.pi * math.sqrt(3) / 8},
    "fcc": {"atoms": 4, "coordination": 12, "apf": math.pi * math.sqrt(2) / 6},
    "hcp": {"atoms": 6, "coordination": 12, "apf": math.pi / (3 * math.sqrt(2))},
}


class LatticeError(ValueError):
    pass


def lattice_parameter(structure: str, radius: float) -> float:
    if structure not in STRUCTURES:
        raise LatticeError(f"unknown structure {structure!r}; choose {sorted(STRUCTURES)}")
    if radius <= 0:
        raise LatticeError("radius must be positive")
    if structure == "sc":
        return 2 * radius
    if structure == "bcc":
        return 4 * radius / math.sqrt(3)
    if structure == "fcc":
        return 4 * radius / math.sqrt(2)
    return 2 * radius  # hcp a = 2r


def analyse(structure: str, radius: float, weight: float) -> dict:
    if weight <= 0:
        raise LatticeError("atomic weight must be positive")
    info = STRUCTURES.get(structure)
    if info is None:
        raise LatticeError(f"unknown structure {structure!r}; choose {sorted(STRUCTURES)}")
    a_nm = lattice_parameter(structure, radius)
    a_cm = a_nm * 1e-7
    volume_cell = a_cm ** 3
    if structure == "hcp":
        volume_cell *= 1.633  # ideal c/a
    density = info["atoms"] * weight / (AVOGADRO * volume_cell)
    return {
        "structure": structure,
        "lattice_parameter_nm": a_nm,
        "atoms_per_cell": info["atoms"],
        "coordination_number": info["coordination"],
        "packing_factor": round(info["apf"], 4),
        "density_g_cm3": round(density, 3),
        "c_over_a": 1.633 if structure == "hcp" else None,
    }


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("analyse")
    p.add_argument("--structure", required=True, choices=sorted(STRUCTURES))
    p.add_argument("--radius", type=float, required=True)
    p.add_argument("--weight", type=float, required=True)
    p.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)

    try:
        result = analyse(args.structure, args.radius, args.weight)
    except LatticeError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    if args.json:
        print(json.dumps(result, indent=2))
        return 0
    print(f"structure          {result['structure']}")
    print(f"lattice parameter  {result['lattice_parameter_nm']:.4f} nm")
    print(f"atoms per cell     {result['atoms_per_cell']}")
    print(f"coordination       {result['coordination_number']}")
    print(f"packing factor     {result['packing_factor']}")
    print(f"density            {result['density_g_cm3']} g/cm^3")
    if result["c_over_a"]:
        print(f"c/a (ideal)        {result['c_over_a']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
