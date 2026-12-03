#!/usr/bin/env python3
"""Validate an STL mesh for CAD exchange and printing.

Usage:
  stl_check.py analyse part.stl [--json]

Reports format, triangle count, bounding box, volume, degenerate triangles and
watertightness (every edge shared by exactly two triangles). Exit 1 if the mesh
is not watertight or contains degenerate triangles.
"""

from __future__ import annotations

import argparse
import json
import math
import struct
import sys
from collections import Counter
from pathlib import Path


class StlError(ValueError):
    pass


def read_stl(data: bytes) -> tuple[list[tuple[tuple[float, float, float], ...]], str]:
    if len(data) >= 84:
        count = struct.unpack_from("<I", data, 80)[0]
        if 84 + 50 * count == len(data):
            triangles = []
            for i in range(count):
                offset = 84 + 50 * i + 12
                values = struct.unpack_from("<9f", data, offset)
                triangles.append(tuple(values[j:j + 3] for j in (0, 3, 6)))
            return triangles, "binary"

    text = data.decode("utf-8", errors="replace")
    if "facet" not in text:
        raise StlError("not a binary or ASCII STL file")
    vertices: list[tuple[float, float, float]] = []
    for line in text.splitlines():
        parts = line.split()
        if len(parts) == 4 and parts[0] == "vertex":
            vertices.append((float(parts[1]), float(parts[2]), float(parts[3])))
    if not vertices or len(vertices) % 3:
        raise StlError("ASCII STL has an incomplete triangle")
    return [tuple(vertices[i:i + 3]) for i in range(0, len(vertices), 3)], "ascii"


def _key(vertex) -> tuple[float, float, float]:
    return tuple(round(value, 6) for value in vertex)


def _area(triangle) -> float:
    a, b, c = triangle
    ab = [b[i] - a[i] for i in range(3)]
    ac = [c[i] - a[i] for i in range(3)]
    cross = [ab[1] * ac[2] - ab[2] * ac[1],
             ab[2] * ac[0] - ab[0] * ac[2],
             ab[0] * ac[1] - ab[1] * ac[0]]
    return 0.5 * math.sqrt(sum(x * x for x in cross))


def _volume(triangle) -> float:
    a, b, c = triangle
    return (a[0] * (b[1] * c[2] - b[2] * c[1])
            - a[1] * (b[0] * c[2] - b[2] * c[0])
            + a[2] * (b[0] * c[1] - b[1] * c[0])) / 6.0


def analyse(path: Path) -> dict:
    triangles, fmt = read_stl(path.read_bytes())
    if not triangles:
        raise StlError("no triangles")
    points = [v for tri in triangles for v in tri]
    xs = [p[0] for p in points]
    ys = [p[1] for p in points]
    zs = [p[2] for p in points]

    edges: Counter = Counter()
    degenerate = 0
    volume = 0.0
    for tri in triangles:
        if _area(tri) < 1e-12:
            degenerate += 1
        volume += _volume(tri)
        keys = [_key(v) for v in tri]
        for a, b in ((0, 1), (1, 2), (2, 0)):
            edges[tuple(sorted((keys[a], keys[b])))] += 1

    bad_edges = sum(1 for count in edges.values() if count != 2)
    return {
        "file": str(path),
        "format": fmt,
        "triangles": len(triangles),
        "vertices": len({_key(v) for v in points}),
        "bbox": {"min": [min(xs), min(ys), min(zs)],
                 "max": [max(xs), max(ys), max(zs)]},
        "volume": abs(volume),
        "degenerate": degenerate,
        "boundary_edges": bad_edges,
        "watertight": bad_edges == 0,
    }


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("analyse")
    p.add_argument("path")
    p.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)

    try:
        result = analyse(Path(args.path))
    except (OSError, StlError, struct.error) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    if args.json:
        print(json.dumps(result, indent=2))
    else:
        bmin, bmax = result["bbox"]["min"], result["bbox"]["max"]
        print(f"format        {result['format']}")
        print(f"triangles     {result['triangles']}  vertices {result['vertices']}")
        print(f"bbox          [{bmin[0]:g}, {bmin[1]:g}, {bmin[2]:g}] .. "
              f"[{bmax[0]:g}, {bmax[1]:g}, {bmax[2]:g}]")
        print(f"volume        {result['volume']:.6g}")
        print(f"degenerate    {result['degenerate']}")
        print(f"boundary      {result['boundary_edges']} bad edge(s)")
        print("WATERTIGHT" if result["watertight"] else "NOT WATERTIGHT")
    return 0 if result["watertight"] and result["degenerate"] == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
