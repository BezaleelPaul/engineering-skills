---
name: pipelines-etl
description: Build batch pipelines that can be rerun - DAG dependencies and critical path, idempotent writes, orchestration and backfills, retries and data contracts, with a runnable DAG planner. Use when a pipeline is late, when a rerun duplicates rows, or when a backfill takes longer than the outage it repairs.
origin: Engineering-Intelligence/engineering-skills
---

# 1. Definition and objectives

A pipeline is a dependency graph with side effects. This skill plans the graph and
makes the side effects idempotent, because every operational incident ends with
"rerun it" and only idempotent pipelines survive that sentence.

Taxonomy subdomain: `de.pipelines-etl` (prerequisite `de.sql-querying`).

# 2. Prerequisite knowledge

- SQL and data modelling
- Scheduling and cron
- Transactions and idempotency
- Basic distributed-systems failure modes

# 3. Level classification

| Level | Capability |
|---|---|
| 1 Basic | Write a script that moves data; schedule it |
| 2 Intermediate | DAG with clear tasks; idempotent writes; retries and backfills |
| 3 Advanced | Exactly-once semantics, late data, orchestration at scale |
| 4 Expert | Platform or framework contributions with measured reliability |

This skill is written at **level 2**.

# 4. Tools and dependencies

```
tools/dag.py    topological order, critical path, makespan, cycle detection
tests/test_dag.py
```

Static planning with unlimited parallelism. Real schedulers have resource limits
and queues; the makespan is a lower bound, and the critical path is where to add
capacity.

# 5. Engineering methodology

1. **Draw the DAG**: tasks as nodes, data dependencies as edges.
2. **Make each task idempotent**: delete-and-insert a partition, or upsert on a key.
3. **Own the partition**: one run owns one date/tenant slice.
4. **Fail loudly**: no silent partial success.
5. **Plan backfills** from the same code path as the daily run.
6. **Monitor freshness and volume**, not just exit codes.

# 6. Practical implementation procedures

1. Write the tasks and durations.
2. Check the order and the critical path:

   ```sh
   python3 tools/dag.py plan --jobs "a:5,b:3,c:4,d:2" \
     --deps "b<-a,c<-a,d<-b,d<-c"
   # order a -> b -> c -> d
   # makespan 11  critical path a -> c -> d
   ```

3. Reduce the makespan by splitting the critical path, not by adding workers to a
   branch that is not on it.
4. Make the write idempotent:

   ```sql
   BEGIN;
   DELETE FROM daily WHERE day = :day;
   INSERT INTO daily SELECT ... WHERE day = :day;
   COMMIT;
   ```

5. Retry with backoff only for transient errors; surface the rest.
6. Backfill by running the same task per partition, bounded in parallel.
7. Record row counts and freshness per partition; alert on anomalies.

**Acceptance:** DAG acyclic and ordered, tasks idempotent, retries classified,
backfill path tested.

**Stop condition:** a task cannot be made idempotent — stop; make it a staging
step with an explicit commit point before it writes to the serving table.
**Rollback:** rerun the affected partitions from the last good commit.

# 7. Common mistakes and debugging

| Symptom | Cause | Fix |
|---|---|---|
| Rerun duplicates rows | append without a key | delete-partition or upsert |
| Backfill overwrites good data | no partition ownership | one run per partition |
| Pipeline "succeeds" with no data | exit code only | check row counts |
| One slow task blocks all | critical path | split or parallelise it |
| Retries hammer a dead service | no backoff | exponential backoff + jitter |
| Partial write visible | no transaction | stage then swap |
| Late data changes history | no reprocessing window | bounded lateness + backfill |

# 8. Real-world examples

A diamond DAG with durations `a=5, b=3, c=4, d=2` has a makespan of 11 and a
critical path `a → c → d`. Adding a worker to `b` changes nothing; splitting `c`
into two 2-unit tasks changes everything. The critical path is the only place
capacity pays.

## Idempotency in one line

`DELETE` then `INSERT` for the partition inside one transaction, or `MERGE` on the
natural key. A pipeline without one of those duplicates rows on the first retry,
and retries are not exceptional — they are the normal operation.

# 9. Safety and reliability considerations

- Pipelines touch production data; a bad backfill is an incident.
- Access to source and sink should be least-privilege and auditable.
- Late and duplicate events are normal; design for them.
- Keep run metadata (code version, parameters) with the output.

# 10. Assessment and validation

- `python3 -m unittest discover -s tests` passes.
- Given a DAG, the learner computes the critical path and proposes the fix.
- A rerun of the same partition leaves the table unchanged.

# 11. Sources and attribution

- Kleppmann, *Designing Data-Intensive Applications* — batch processing.
- Reis & Housley, *Fundamentals of Data Engineering* — pipeline practice.
- `de.sql-querying` — the transformations.
- `de.data-quality-governance` — freshness and ownership.

# 12. Competency requirements for progression

- **L1:** script and schedule a job.
- **L2:** DAG, idempotency, retries, backfills.
- **L3:** exactly-once and late data at scale.
- **L4:** platform contributions with measured reliability.
