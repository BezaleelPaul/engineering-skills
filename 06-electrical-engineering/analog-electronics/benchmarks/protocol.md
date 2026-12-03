# Benchmark protocol — analog stage

Baseline: compute gain only.

## Tasks

- easy: gain for an inverting stage
- medium: check bandwidth for a given part and gain
- hard: a stage that passes bandwidth but fails slew at the target signal

## Metrics

| Metric | Definition |
|---|---|
| gain | configuration and sign correct |
| bandwidth | GBW/gain applied |
| slew | required vs available at the real signal |
| bench correlation | measured within tolerance |

## Procedure

1. Provide three signal requirements and part datasheets.
2. Baseline vs treatment.
3. Score whether slew was checked, not just gain.

## Status

Unbenchmarked. The bandwidth-passes-slew-fails case is the discriminating task.
