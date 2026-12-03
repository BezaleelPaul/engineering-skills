# Fundamentals

## Two clocks

- **Event time**: when the event happened.
- **Processing time**: when it was handled.

Processing time is simple and wrong for anything that must reconcile with history.
Event time is correct and requires a policy for lateness.

## Watermark

```
watermark = max event time seen − allowed lateness
```

The system's claim that no more events before the watermark are expected. It is a
heuristic, not a guarantee; late events still arrive.

## Lateness policy

Every event older than the watermark needs a decision:

1. Drop it and count it.
2. Send it to a side output for reprocessing.
3. Update the emitted window (allowed lateness in the model).

The wrong answer is "whichever the default did".

## Windows

| Window | Definition | Use |
|---|---|---|
| tumbling | fixed, non-overlapping | per-minute/hour totals |
| sliding | fixed size, moving start | moving averages |
| session | gap-based | user activity |

Windows are half-open `[start, start + size)`. An event at the boundary belongs to
the later window, and that convention must be documented.

## Triggers

Emit early for latency, on the watermark for completeness, and on late events if
the sink supports updates. Early results must be labelled as provisional or the
dashboard will disagree with the final number.

## Exactly-once

The source must be replayable (offsets), the sink transactional or idempotent
(upsert on window + key), and the commit must follow the write. Without all three,
you have at-least-once, which is fine if the sink deduplicates.

## Ordering

Ordering is guaranteed per partition, not across a topic. Key events by the entity
whose order matters; otherwise two updates can arrive reversed.

## Backpressure and lag

If input outruns the consumer, lag grows. The fix is more partitions and consumers
up to the partition count, lighter processing, or accepting the loss. Hiding it by
dropping is an outage with a clean exit code.

## State

Windows, joins and deduplication hold state. State needs a TTL and a cleanup
policy, or the job grows until it fails.
