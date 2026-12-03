# Benchmark protocol — SLAM evaluation

Baseline: eyeball the map.

## Tasks

- easy: ATE for two short trajectories
- medium: distinguish global offset from local drift
- hard: a scale error that looks like a loop-closure failure

## Metrics

| Metric | Definition |
|---|---|
| ATE/RPE | both computed on aligned data |
| diagnosis | failure mode named correctly |
| multi-sequence | more than one run |
| task tolerance | stated |

## Procedure

1. Provide three trajectory pairs with seeded error types.
2. Baseline vs treatment.
3. Score the diagnosis, not just the numbers.

## Status

Unbenchmarked. The scale-error case is the discriminating task.
