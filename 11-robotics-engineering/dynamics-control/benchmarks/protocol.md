# Benchmark protocol — control tuning

Baseline: tune on hardware by trial and error.

## Tasks

- easy: P-only offset on a first-order plant
- medium: PI tuning to remove offset within overshoot limit
- hard: saturation windup that ruins the step response

## Metrics

| Metric | Definition |
|---|---|
| offset | steady-state error after tuning |
| overshoot | within the requirement |
| saturation | limit respected, anti-windup present |
| hardware match | measured response close to simulation |

## Procedure

1. Provide three plants, one with a tight actuator limit.
2. Baseline vs treatment.
3. Score metrics and whether saturation was handled.

## Status

Unbenchmarked. The windup case is the discriminating task.
