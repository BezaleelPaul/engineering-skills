# Benchmark protocol — magnetics

Baseline: pick an inductor by inductance value only.

## Tasks

- easy: size L for a buck converter
- medium: check saturation at peak current
- hard: a design that meets ripple but saturates when hot

## Metrics

| Metric | Definition |
|---|---|
| ripple | meets the target |
| saturation | B_peak < B_sat with margin at temperature |
| thermal | winding/core loss acceptable |
| bench | measured ripple/current matches |

## Procedure

1. Provide three specifications with one hot-saturation trap.
2. Baseline vs treatment.
3. Score whether flux was checked, not just inductance.

## Status

Unbenchmarked. The hot-saturation case is the discriminating task.
