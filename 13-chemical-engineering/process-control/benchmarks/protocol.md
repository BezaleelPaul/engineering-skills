# Benchmark protocol — process control

Baseline: tuning copied from a similar loop.

## Tasks

- easy: ZN gains from a step test
- medium: IMC with an explicit closed-loop time
- hard: a dead-time-dominated loop that cannot be tuned fast

## Metrics

| Metric | Definition |
|---|---|
| model | K, tau, dead time fitted |
| ratio | dead-time ratio stated |
| tuning | rule and gains documented |
| robustness | detuned and disturbance tested |
| hardware | valve, sampling, anti-windup |

## Procedure

1. Provide three loops, one dead-time dominated.
2. Baseline vs treatment.
3. Score the model fit and the robustness test, not the speed.

## Status

Unbenchmarked. The dead-time case is the discriminating one.
