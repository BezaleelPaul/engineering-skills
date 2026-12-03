# Benchmark protocol — relational modelling

Baseline: one wide table with a surrogate key.

## Tasks

- easy: candidate keys for a small relation
- medium: 3NF decomposition of a transitive dependency
- hard: a 3NF/B-CNF trade-off where the dependency is worth keeping

## Metrics

| Metric | Definition |
|---|---|
| keys | candidate keys computed, not assumed |
| dependencies | stated from the domain |
| form | 3NF/BCNF checked with reasons |
| decomposition | lossless and dependencies preserved or waived |
| constraints | keys enforced in the schema |

## Procedure

1. Provide three schemas, one with a hidden transitive dependency.
2. Baseline vs treatment.
3. Score the key derivation and the decomposition reasoning.

## Status

Unbenchmarked. The 3NF/BCNF trade-off is the discriminating task.
