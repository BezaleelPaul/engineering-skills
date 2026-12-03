# Benchmark protocol — industrial automation

Baseline: a program that runs the normal sequence.

## Tasks

- easy: utilisation and bound for a task set
- medium: exact schedulability when the bound fails
- hard: an interlock that is software-only for a hazard a person can reach

## Metrics

| Metric | Definition |
|---|---|
| schedule | utilisation and response times computed |
| margin | worst case includes blocking and jitter |
| interlock | hazard, PL and independence |
| alarms | prioritised, not flooding |
| commissioning | fault injection recorded |

## Procedure

1. Provide three systems, one with a safety interlock in ordinary logic.
2. Baseline vs treatment.
3. Score the schedulability evidence and the interlock rating.

## Status

Unbenchmarked. The software-only interlock is the discriminating case.
