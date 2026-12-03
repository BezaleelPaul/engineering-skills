# Benchmark protocol — packaging

Baseline: choose the smallest package that fits.

## Tasks

- easy: shear strain for a CTE stack
- medium: fatigue life and a geometry fix
- hard: a package that passes reflow and fails temperature cycling

## Metrics

| Metric | Definition |
|---|---|
| stack | CTE and thickness stated |
| strain | computed from geometry |
| life | Coffin-Manson cycles |
| thermal | θjc and Tj checked |
| qualification | cycling profile and results |

## Procedure

1. Provide three packages, one fatigue-limited.
2. Baseline vs treatment.
3. Score the strain reasoning and the qualification evidence.

## Status

Unbenchmarked. The fatigue-limited package is the discriminating case.
