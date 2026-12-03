#!/usr/bin/env python3
"""Compare two build-output trees for reproducibility.

Usage:
  repro_check.py compare out-a out-b [--ignore "*.log"] [--json]

Hashes file contents by relative path; reports missing, extra and differing
files. Exit 1 if the trees differ, 0 if byte-identical (ignoring configured
patterns). Timestamps are irrelevant by design.
"""

from __future__ import annotations

import argparse
import fnmatch
import hashlib
import json
import sys
from pathlib import Path


class ReproError(ValueError):
    pass


def digest(path: Path) -> str:
    hasher = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(65536), b""):
            hasher.update(chunk)
    return hasher.hexdigest()


def snapshot(root: Path, ignore: list[str]) -> dict[str, str]:
    if not root.is_dir():
        raise ReproError(f"not a directory: {root}")
    files: dict[str, str] = {}
    for path in sorted(root.rglob("*")):
        if not path.is_file():
            continue
        rel = path.relative_to(root).as_posix()
        if any(fnmatch.fnmatch(rel, pattern) for pattern in ignore):
            continue
        files[rel] = digest(path)
    return files


def compare(a: Path, b: Path, ignore: list[str]) -> dict:
    left = snapshot(a, ignore)
    right = snapshot(b, ignore)
    only_left = sorted(set(left) - set(right))
    only_right = sorted(set(right) - set(left))
    different = sorted(name for name in set(left) & set(right) if left[name] != right[name])
    return {
        "left": str(a),
        "right": str(b),
        "files_left": len(left),
        "files_right": len(right),
        "only_left": only_left,
        "only_right": only_right,
        "different": different,
        "identical": not (only_left or only_right or different),
    }


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("compare")
    p.add_argument("left")
    p.add_argument("right")
    p.add_argument("--ignore", action="append", default=[])
    p.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)

    try:
        result = compare(Path(args.left).resolve(), Path(args.right).resolve(), args.ignore)
    except ReproError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    if args.json:
        print(json.dumps(result, indent=2))
    else:
        print(f"{result['files_left']} vs {result['files_right']} file(s)")
        for name in result["only_left"]:
            print(f"  only in left:  {name}")
        for name in result["only_right"]:
            print(f"  only in right: {name}")
        for name in result["different"]:
            print(f"  different:     {name}")
        print("REPRODUCIBLE" if result["identical"] else "DIFFERENT")
    return 0 if result["identical"] else 1


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
