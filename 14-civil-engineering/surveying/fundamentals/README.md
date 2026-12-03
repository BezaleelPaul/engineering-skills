# Fundamentals

## Bearings and coordinates

```
ΔE = d sin θ
ΔN = d cos θ
```

`θ` is the bearing clockwise from north. The convention matters; a bearing measured
from east silently rotates every coordinate.

## Traverse

A series of legs between control points. An open traverse starts and ends at known
points; a closed loop returns to the start. Both have a closure requirement.

## Closure

```
closure = √(ΣΔE² + ΣΔN²)
precision = perimeter / closure
```

A 1:10,000 traverse is tighter than 1:1,000. The specification comes from the use:
setting out a machine base needs more than a site plan.

## Adjustment

Distribute the misclosure by a documented method (Bowditch, transit) only if it is
within tolerance. Adjustment hides errors of the same size as the correction.

## Levelling

A level run between benchmarks; close it on a known point and compare. Refraction
and instrument error accumulate with distance.

## Datums and projections

Coordinates live in a datum and a projection. Scale factors and grid convergence
matter for large areas; a transformation between datums is not a translation.

## GNSS

Satellite positioning gives ellipsoidal height; a geoid model converts to
orthometric. Using ellipsoidal height as elevation is a common and large error.

## Setting out

From control, with a check shot. A structure set out from a single point without a
check can be rotated or displaced by an undetected error.
