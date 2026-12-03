---
name: sql-querying
description: Write SQL that is correct and know why it is slow - join semantics, NULL three-valued logic, aggregation and window functions, index selectivity and join-cost plans, with a runnable cost model. Use when a query returns the wrong row count, when a join order surprises the planner, or when a report is slow for a reason nobody can name.
origin: Engineering-Intelligence/engineering-skills
---

# 1. Definition and objectives

SQL is declarative, but its semantics are precise and its performance is physical.
This skill separates the two: get the row set right, then reason about the plan.

Taxonomy subdomain: `de.sql-querying` (prerequisite `de.relational-modeling`).

# 2. Prerequisite knowledge

- Relational algebra: selection, projection, join
- Keys and constraints
- Indexes and B-trees
- Basic aggregation

# 3. Level classification

| Level | Capability |
|---|---|
| 1 Basic | SELECT/WHERE/JOIN/GROUP BY correct on small data |
| 2 Intermediate | Outer joins, NULL semantics, windows, read a plan |
| 3 Advanced | Tune at scale: statistics, partitioning, plan shapes |
| 4 Expert | Engine-level optimisation or query-language contributions |

This skill is written at **level 2**.

# 4. Tools and dependencies

```
tools/cost.py    join-method cost comparison from cardinalities and selectivity
tests/test_cost.py
```

A small analytical model. Real planners use histograms, correlated columns and
I/O costs; the tool shows the shape of the decision, not the engine's number.

# 5. Engineering methodology

1. **State the result in words** and the expected row count.
2. **Write the row set** with explicit joins; avoid implicit comma joins.
3. **Check NULL logic** wherever a predicate or outer join is involved.
4. **Aggregate after filtering**, and use `HAVING` for aggregate predicates.
5. **Read the plan**; change the query or the index, not the database randomly.

# 6. Practical implementation procedures

1. Write the query and the expected cardinality.
2. Check an inner join first, then add the outer side deliberately:

   ```sql
   SELECT c.id, COUNT(o.id)
   FROM customers c
   LEFT JOIN orders o ON o.customer_id = c.id
   GROUP BY c.id;
   ```

   `COUNT(o.id)` counts matches; `COUNT(*)` counts the null-extended row as one.

3. Check `NOT IN` with NULLs: it returns no rows if the subquery yields NULL.
   Prefer `NOT EXISTS`.
4. Compare join strategies:

   ```sh
   python3 tools/cost.py join --left 10 --right 1000000 --selectivity 0.001 --index
   # nested  cost 199,326
   # hash    cost 1,000,010
   # merge   cost 20,931,612
   # cheapest nested  rows 10,000.0
   ```

5. Read `EXPLAIN`; check estimated versus actual rows.
6. Add an index for the selective predicate, then re-measure.

**Acceptance:** expected cardinality stated, NULL and outer-join behaviour verified,
plan read and measured.

**Stop condition:** the plan is dominated by an estimate that is wrong by orders of
magnitude — stop and fix statistics or the query shape, not the hardware.
**Rollback:** keep the previous query and plan with the measurement.

# 7. Common mistakes and debugging

| Symptom | Cause | Fix |
|---|---|---|
| Row count too high | many-to-many join fan-out | pre-aggregate or DISTINCT on the right key |
| `NOT IN` returns nothing | NULL in the subquery | `NOT EXISTS` |
| `COUNT(*)` off by one per group | outer join null row | `COUNT(column)` |
| Duplicate rows after join | missing key in the join | join on the full key |
| Slow for a selective filter | no index or wrong order | index the predicate, check stats |
| Aggregate filter in WHERE | `WHERE` runs before grouping | `HAVING` |
| Window without partition | global instead of per group | add `PARTITION BY` |

# 8. Real-world examples

A 10-row dimension probed against a 1,000,000-row fact with 0.1% selectivity:

```
nested loop with index  199,326
hash join             1,000,010
sort-merge           20,931,612
```

The plan changes with size and selectivity, not with SQL style. The same query on
two tables of 1,000 rows is cheapest as a hash join; the index probe wins only when
the outer side is small and the predicate selective.

## The NULL trap

```sql
SELECT * FROM t WHERE x NOT IN (SELECT y FROM s);
```

If `s.y` contains one NULL, the result is empty — not "everything not in the
list". `NOT EXISTS` has the semantics people intend.

# 9. Safety and reliability considerations

- Parameterise queries; string concatenation is injection.
- `UPDATE`/`DELETE` without a `WHERE` is an outage; test the predicate as a
  `SELECT` first.
- Long transactions hold locks; keep them short.
- Row-level security and views are part of the query surface.

# 10. Assessment and validation

- `python3 -m unittest discover -s tests` passes.
- Given expected cardinalities, the learner predicts the join the planner chooses.
- `EXPLAIN` confirms the plan and the measured time.

# 11. Sources and attribution

- Date, *SQL and Relational Theory* — semantics.
- Garcia-Molina, Ullman & Widom, *Database Systems* — cost-based planning.
- `de.relational-modeling` — the schema being queried.
- `de.pipelines-etl` — where the queries run.

# 12. Competency requirements for progression

- **L1:** basic SELECT/WHERE/JOIN/GROUP BY.
- **L2:** outer joins, NULL logic, windows, plans.
- **L3:** tuning at scale.
- **L4:** engine-level optimisation.
