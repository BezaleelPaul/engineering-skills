# Benchmark protocol — aerospace structures

Baseline: size by yield stress.

## Tasks

- easy: bending stress in a member
- medium: buckling with two end conditions
- hard: a repair that changes K from 0.5 to 1

## Metrics

| Metric | Definition |
|---|---|
| load path | stated and continuous |
| bending | stress at the critical section |
| buckling | Euler with the real K |
| fatigue | concentrations and cycles |
| margin | allowable/(load × factor) − 1 |

## Procedure

1. Provide three members, one stability-limited.
2. Baseline vs treatment.
3. Score the buckling and fatigue reasoning, not the yield check.

## Status

Unbenchmarked. The repair changing K is the discriminating case.
