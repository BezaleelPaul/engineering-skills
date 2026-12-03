# Benchmark protocol — production planning

Baseline: reorder when it looks low.

## Tasks

- easy: EOQ for a demand and cost pair
- medium: safety stock and ROP for a service level
- hard: a service target that needs more buffer than the cash allows

## Metrics

| Metric | Definition |
|---|---|
| separation | cycle and safety stock distinguished |
| service | level stated and justified per class |
| variability | lead-time demand SD used |
| capacity | plan checked against capacity |
| review | policy measured over a cycle |

## Procedure

1. Provide three items, one with highly variable demand.
2. Baseline vs treatment.
3. Score the service-level reasoning and the capacity check.

## Status

Unbenchmarked. The cash-constrained service target is the discriminating case.
