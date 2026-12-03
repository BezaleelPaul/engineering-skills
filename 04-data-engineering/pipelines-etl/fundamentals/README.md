# Fundamentals

## DAG

A directed acyclic graph of tasks. An edge `a → b` means `b` consumes what `a`
produces. A cycle is a deadlock in the scheduler and usually a modelling mistake.

## Topological order

Any order where every task follows its dependencies. The order is not unique; the
scheduler may run independent tasks concurrently.

## Critical path

The longest dependency chain by duration. With unlimited parallelism the makespan
equals the critical path length. Adding capacity off the critical path does not
reduce the makespan.

## Idempotency

Running a task twice has the same effect as running it once. Two reliable patterns:

- **Partition replace**: delete the target partition, insert it, commit.
- **Upsert**: merge on a stable key.

Append-only without a key is the opposite of idempotent; the first retry doubles
the data.

## Partition ownership

One run owns one slice (date, tenant, region). Ownership makes reruns and backfills
safe and keeps concurrent runs from fighting.

## Retries

Classify errors:

- **Transient** (timeout, 503): retry with exponential backoff and jitter.
- **Permanent** (schema mismatch, bad input): fail and page; retrying wastes time
  and hides the cause.

## Exactly-once

True exactly-once needs transactional sinks or idempotent writes plus deduplication.
At-least-once delivery is the norm; the sink makes it effectively once.

## Late data

Events arrive after their window. Define an allowed lateness and a reprocessing
path; "the daily number changed" is not a bug if the policy says so.

## Freshness and volume

Monitor the age of the newest partition and the row count per run. An exit code of
zero with zero rows is a failure that most schedulers call success.
