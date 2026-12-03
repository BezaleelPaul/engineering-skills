# Example: where to add capacity

```sh
python3 tools/dag.py plan --jobs "a:5,b:3,c:4,d:2" \
  --deps "b<-a,c<-a,d<-b,d<-c"
# order a -> b -> c -> d
# makespan 11  critical path a -> c -> d
```

`a` and `c` are on the critical path; `b` is not. Doubling workers for `b` leaves
the makespan at 11. Splitting `c` into two 2-unit tasks, or parallelising it by
partition, reduces the makespan to 9.

## The rerun test

Run the daily task twice. If the table has twice the rows, the task is not
idempotent and the next incident will make it worse.

```sql
BEGIN;
DELETE FROM daily WHERE day = :day;
INSERT INTO daily
SELECT ... FROM staging WHERE day = :day;
COMMIT;
```

The same code path handles the backfill: loop over days, run the task, bound the
parallelism.

## When the retry is the bug

A permanent failure (schema changed, key missing) retried ten times with backoff
turns a five-minute fix into an hour of noise and a queue of duplicates. Retry
transient errors; page on the rest.
