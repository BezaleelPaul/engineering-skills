# Procedure: write and check a query

1. State the result in words and the expected row count.
2. Identify the grain of each input (one row per what?).
3. Write explicit joins on complete keys.
4. Decide inner versus outer deliberately; check the NULL-extended side.
5. Filter rows in `WHERE`, groups in `HAVING`.
6. Use `NOT EXISTS` instead of `NOT IN` when NULLs are possible.
7. Aggregate, then add windows if needed; check the frame and partition.
8. Read the plan; compare estimated and actual rows.
9. Add or change an index for the selective predicate; re-measure.

**Acceptance:** cardinality stated and matched, NULL/outer behaviour verified, plan
read and measured.

**Stop:** a plan estimate is wrong by orders of magnitude.

**Rollback:** keep the previous query and plan with the measurement.
