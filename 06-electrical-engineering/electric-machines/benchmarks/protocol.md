# Benchmark protocol — motor sizing

Baseline: pick a motor by power rating.

## Tasks

- easy: torque from power and speed
- medium: size through a gearbox with losses
- hard: a low-speed, high-torque duty that overheats without a gearbox

## Metrics

| Metric | Definition |
|---|---|
| torque/speed | correct at the operating point |
| efficiency | power balance closed |
| gearbox | ratio and loss included |
| thermal | low-speed duty addressed |

## Procedure

1. Provide three load profiles, one low-speed.
2. Baseline vs treatment.
3. Score the sizing and whether thermal was considered.

## Status

Unbenchmarked. The low-speed case is the discriminating task.
