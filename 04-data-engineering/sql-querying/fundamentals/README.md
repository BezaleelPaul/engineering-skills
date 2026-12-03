# Fundamentals

## Relational algebra to SQL

| Algebra | SQL |
|---|---|
| selection σ | `WHERE` |
| projection π | `SELECT` (with duplicate rules) |
| join ⋈ | `JOIN ... ON` |
| union ∪ | `UNION` |
| difference − | `EXCEPT` |

A query is a map from relations to a relation. The plan is how the engine computes
it; the result must not depend on the plan.

## Join semantics

- **Inner**: only matching pairs.
- **Left/right outer**: unmatched rows preserved with NULLs.
- **Semi**: rows with at least one match (`EXISTS`); does not duplicate.
- **Anti**: rows with no match (`NOT EXISTS`).

Fan-out is the classic bug: joining a one-to-many table and aggregating without a
pre-aggregate multiplies the measure.

## NULL and three-valued logic

`NULL` means unknown, not zero or empty. `NULL = NULL` is unknown, so `WHERE`
excludes it. Consequences:

- `COUNT(*)` counts rows; `COUNT(col)` skips NULLs.
- `NOT IN (subquery with NULL)` yields no rows.
- `x <> 5` does not include rows where `x` is NULL.

## Aggregation

`WHERE` filters rows before grouping; `HAVING` filters groups. Selecting a column
that is neither grouped nor aggregated is invalid (or arbitrary in permissive
engines).

## Window functions

```sql
SUM(amount) OVER (PARTITION BY customer ORDER BY ts
                  ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW)
```

A window computes over a frame without collapsing rows. Missing `PARTITION BY`
turns a per-group calculation into a global one.

## Indexes and selectivity

A B-tree index helps when the predicate is selective and the index covers the
access path. Low selectivity (most rows match) makes a scan cheaper. Composite
indexes are ordered: the leading column must appear in the predicate.

## Join methods

| Method | Cost shape | Wins when |
|---|---|---|
| nested loop | left × right, or left + matched·log(right) with index | small outer, selective inner |
| hash | left + right | large equi-join |
| sort-merge | n log n + m log m + n + m | pre-sorted inputs, range joins |

## Reading a plan

Look for the largest estimated-versus-actual row discrepancy. That node is where
the planner's model is wrong, and it is usually the cause of the slow query.
