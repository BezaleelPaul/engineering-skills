# Benchmark protocol — ceramics

Baseline: apply a metal safety factor to the mean strength.

## Tasks

- easy: failure probability at a stress
- medium: allowable stress for a reliability target, with size correction
- hard: a part that passes a strength test and cracks on cool-down

## Metrics

| Metric | Definition |
|---|---|
| distribution | Weibull `σ0`, `m` sourced |
| reliability | target stated and met |
| size | volume correction applied |
| thermal shock | checked separately |
| inspection | proof test or NDE specified |

## Procedure

1. Provide three designs, one thermal-shock limited.
2. Baseline vs treatment.
3. Score the distribution and thermal-shock reasoning, not the safety factor.

## Status

Unbenchmarked. The thermal-shock case is the discriminating task.
