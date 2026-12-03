# Benchmark protocol — SQL querying

Baseline: a query that returns the right answer on the sample.

## Tasks

- easy: correct aggregation with an outer join
- medium: the same query at 1000× the row count
- hard: a `NOT IN` with a NULL that silently returns nothing

## Metrics

| Metric | Definition |
|---|---|
| row set | expected cardinality stated and matched |
| NULL logic | outer join and anti-join correct |
| plan | join method explained from size/selectivity |
| index | selective predicate served by an index |
| measurement | plan and time recorded |

## Procedure

1. Provide three queries, one with the NULL trap.
2. Baseline vs treatment.
3. Score correctness first, then the plan reasoning.

## Status

Unbenchmarked. The NULL anti-join is the discriminating task.
