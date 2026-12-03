# Benchmark protocol — agent trajectory

Baseline: check the final answer only.

## Tasks

- easy: a two-step tool task
- medium: a task where the agent duplicates a call
- hard: a task where the agent answers before the evidence

## Metrics

| Metric | Definition |
|---|---|
| exact | trajectory matches, order included |
| P/R/F1 | step-level, duplicates counted |
| loops | consecutive repeats detected |
| budget | structured failure on exhaustion |
| permissions | refused at the boundary |

## Procedure

1. Provide three fixture tasks, one with a seeded loop.
2. Baseline vs treatment.
3. Score the trajectory and the failure handling, not the answer alone.

## Status

Unbenchmarked. The premature-answer case is the discriminating task.
