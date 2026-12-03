# References

- Kleppmann, *Designing Data-Intensive Applications* — batch and stream.
- Reis & Housley, *Fundamentals of Data Engineering* — pipeline design.
- Airflow / Dagster documentation — orchestration concepts.
- `de.sql-querying` — the transformations.
- `de.streaming` — the same ideas with unbounded input.

## Tool limits

`dag.py` computes order, critical path and makespan with unlimited parallelism and
fixed durations. It does not model resource contention, queues, failures or
retries. The critical path is still the right place to look, and the rerun test is
still the right test; the schedule itself is an approximation.
