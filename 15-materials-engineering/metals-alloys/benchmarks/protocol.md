# Benchmark protocol — metals and alloys

Baseline: pick a steel by name and weld it.

## Tasks

- easy: carbon equivalent and a weldability verdict
- medium: select alloy and condition for a service
- hard: a high-strength alloy that is unweldable without a preheat procedure

## Metrics

| Metric | Definition |
|---|---|
| service | load, environment, joining stated |
| condition | heat treatment specified |
| weldability | CE computed, procedure addressed |
| corrosion | environment and couples considered |
| evidence | mill certificate / procedure test |

## Procedure

1. Provide three selections, one with a high-CE trap.
2. Baseline vs treatment.
3. Score the joining and corrosion reasoning, not the yield strength.

## Status

Unbenchmarked. The high-CE case is the discriminating task.
