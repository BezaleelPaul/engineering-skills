# Benchmark protocol — PCB impedance

Baseline: engineer using a generic online calculator with default εr.

## Tasks

- easy: solve 50 Ω microstrip on a given 4-layer stackup
- medium: differential 90 Ω USB pair, including gap and tolerance budget
- hard: a stackup where the nominal solution fails the fab's tolerance, requiring
  a stackup change

## Metrics

| Metric | Definition |
|---|---|
| model accuracy | solved width vs fab solver, in Ω |
| tolerance handling | includes mask/etch/dielectric variation |
| manufacturability | width is routable and within fab capability |
| verification | coupon/TDR plan present |

## Procedure

1. Score designs against the fab's solver output (ground truth).
2. Compare baseline vs treatment on identical stackups.
3. Track the number of boards that need a re-spin.

## Status

Unbenchmarked. Ground truth requires a fabricator stackup and coupon data.
