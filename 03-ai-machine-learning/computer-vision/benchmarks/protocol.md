# Benchmark protocol — vision pipeline

Baseline: a model that scores well on the validation split.

## Tasks

- easy: output shape and parameters for a layer stack
- medium: detection boxes scored at a stated IoU
- hard: a model that passes validation and fails on deployment images

## Metrics

| Metric | Definition |
|---|---|
| geometry | shapes and parameters correct |
| metric | appropriate and threshold stated |
| shift | deployment images tested |
| latency | measured on the target |
| conversion | accuracy re-checked after quantisation |

## Procedure

1. Provide three pipelines, one with a lighting shift.
2. Baseline vs treatment.
3. Score the deployment test and the metric choice, not validation accuracy.

## Status

Unbenchmarked. The distribution-shift case is the discriminating task.
