# Benchmark protocol — reinforcement learning

Baseline: random policy on the same environment.

## Tasks

- easy: converge on an open grid
- medium: converge around an obstacle in a fixed budget
- hard: a configuration where the first policy is a wall-stuck tie

## Metrics

| Metric | Definition |
|---|---|
| success | reaches the goal on a held-out start/map |
| optimality | path length equals the shortest path |
| stability | success across ≥3 seeds |
| budget | episodes and compute reported |
| diagnosis | failure mode named from logs |

## Procedure

1. Provide three environments, one with a tie-break trap.
2. Baseline vs treatment.
3. Score multi-seed stability and the diagnosis, not one lucky seed.

## Status

Unbenchmarked. The tie-break trap is the discriminating task.
