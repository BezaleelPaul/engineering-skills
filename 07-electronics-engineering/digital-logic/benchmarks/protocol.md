# Benchmark protocol — digital logic

Baseline: engineer checking expressions by inspection.

## Tasks

- easy: write the SOP for a 3-input majority function
- medium: prove a mux/decoder implementation equals its specification
- hard: find the counterexample in a minimised expression that fails one corner

## Metrics

| Metric | Definition |
|---|---|
| correctness | equivalence proof matches ground truth |
| counterexample quality | minimal and correct row |
| time | minutes to sign-off |
| misses | faulty expressions passed as correct |

## Procedure

1. Build 10 pairs: 5 equivalent, 5 with a single seeded defect.
2. Baseline: manual review only. Treatment: this procedure.
3. Score misses and false alarms.

## Status

Unbenchmarked. Pair with `rtl-design-review` for the timing half of the problem.
