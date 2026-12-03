#!/usr/bin/env python3
"""Convolution output geometry, parameter count, and box IoU.

Usage:
  vision.py conv --input 224 --kernel 7 --stride 2 --padding 3
  vision.py conv --input 224 --kernel 3 --stride 1 --padding 1 --channels 3 --filters 64
  vision.py iou --a 0,0,10,10 --b 5,5,15,15

Output size: floor((W + 2P - D(K-1) - 1) / S) + 1.
"""

from __future__ import annotations

import argparse
import json
import sys


class VisionError(ValueError):
    pass


def conv(input_size: int, kernel: int, stride: int = 1, padding: int = 0,
         dilation: int = 1, channels: int | None = None,
         filters: int | None = None) -> dict:
    if input_size <= 0 or kernel <= 0 or stride <= 0 or dilation <= 0:
        raise VisionError("input, kernel, stride and dilation must be positive")
    if padding < 0:
        raise VisionError("padding must be non-negative")
    effective = dilation * (kernel - 1) + 1
    numerator = input_size + 2 * padding - effective
    if numerator < 0:
        raise VisionError("kernel is larger than the padded input")
    output = numerator // stride + 1
    result = {"output": output, "effective_kernel": effective,
              "input": input_size, "kernel": kernel, "stride": stride,
              "padding": padding, "dilation": dilation}
    if channels is not None and filters is not None:
        if channels <= 0 or filters <= 0:
            raise VisionError("channels and filters must be positive")
        result["parameters"] = kernel * kernel * channels * filters + filters
    elif (channels is None) != (filters is None):
        raise VisionError("give both --channels and --filters, or neither")
    return result


def parse_box(text: str) -> tuple[float, float, float, float]:
    try:
        x1, y1, x2, y2 = (float(v) for v in text.split(","))
    except ValueError as exc:
        raise VisionError(f"invalid box {text!r}, expected x1,y1,x2,y2") from exc
    if x2 < x1 or y2 < y1:
        raise VisionError("box coordinates must be ordered x1<=x2, y1<=y2")
    return x1, y1, x2, y2


def iou(a: tuple[float, float, float, float],
        b: tuple[float, float, float, float]) -> dict:
    ix1, iy1 = max(a[0], b[0]), max(a[1], b[1])
    ix2, iy2 = min(a[2], b[2]), min(a[3], b[3])
    inter = max(0.0, ix2 - ix1) * max(0.0, iy2 - iy1)
    area_a = (a[2] - a[0]) * (a[3] - a[1])
    area_b = (b[2] - b[0]) * (b[3] - b[1])
    union = area_a + area_b - inter
    if union == 0:
        raise VisionError("boxes have zero area")
    return {"iou": inter / union, "intersection": inter,
            "area_a": area_a, "area_b": area_b}


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="cmd", required=True)

    p = sub.add_parser("conv")
    p.add_argument("--input", type=int, required=True)
    p.add_argument("--kernel", type=int, required=True)
    p.add_argument("--stride", type=int, default=1)
    p.add_argument("--padding", type=int, default=0)
    p.add_argument("--dilation", type=int, default=1)
    p.add_argument("--channels", type=int)
    p.add_argument("--filters", type=int)
    p.add_argument("--json", action="store_true")

    p = sub.add_parser("iou")
    p.add_argument("--a", required=True)
    p.add_argument("--b", required=True)
    p.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)

    try:
        if args.cmd == "conv":
            result = conv(args.input, args.kernel, args.stride, args.padding,
                          args.dilation, args.channels, args.filters)
            if args.json:
                print(json.dumps(result, indent=2))
                return 0
            print(f"output {result['output']}  "
                  f"(effective kernel {result['effective_kernel']})")
            if "parameters" in result:
                print(f"parameters {result['parameters']}")
            return 0
        result = iou(parse_box(args.a), parse_box(args.b))
    except VisionError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    if args.json:
        print(json.dumps(result, indent=2))
        return 0
    print(f"IoU {result['iou']:.4f}  intersection {result['intersection']:.1f}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
