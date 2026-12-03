# Benchmark protocol — combined loading

Baseline: check the largest individual stress against yield.

## Tasks

- easy: combine axial and bending
- medium: add torsion and compute von Mises
- hard: a brittle part where von Mises is the wrong criterion

## Metrics

| Metric | Definition |
|---|---|
| combination | signs and properties correct |
| criterion | matches material behaviour |
| margin | safety factor stated and justified |
| other modes | fatigue checked when cyclic |

## Procedure

1. Provide three cases, one brittle and one cyclic.
2. Baseline vs treatment.
3. Score the criterion choice and whether fatigue was considered.

## Status

Unbenchmarked. The brittle-criterion case is the discriminating task.
