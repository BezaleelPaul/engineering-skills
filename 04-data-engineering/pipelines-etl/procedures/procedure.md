# Procedure: build a batch pipeline

1. Draw the DAG with tasks and data dependencies.
2. Check the topological order and the critical path.
3. Define the partition and its owner.
4. Make each write idempotent (replace partition or upsert).
5. Wrap multi-step writes in a transaction or a stage-and-swap.
6. Classify retryable errors; set backoff and limits.
7. Build the backfill from the same code path as the scheduled run.
8. Monitor freshness, row counts and schema.
9. Test a rerun and a partial failure before production.

**Acceptance:** acyclic DAG, idempotent writes, retries classified, backfill tested.

**Stop:** a task cannot be made idempotent.

**Rollback:** rerun the affected partitions from the last good commit.
