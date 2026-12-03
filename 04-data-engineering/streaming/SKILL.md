---
name: streaming
description: Process unbounded data without guessing about time - event versus processing time, watermarks and allowed lateness, tumbling and sliding windows, exactly-once and backpressure, with a runnable streaming calculator. Use when a streaming count changes after the fact, when late events vanish, or when a consumer falls behind and cannot catch up.
origin: Engineering-Intelligence/engineering-skills
---

# 1. Definition and objectives

A stream is a sequence with no end. The hard part is not moving events; it is
deciding when a window is complete. This skill makes the time model and the
lateness policy explicit.

Taxonomy subdomain: `de.streaming` (prerequisites `de.pipelines-etl`,
`cs.concurrency`).

# 2. Prerequisite knowledge

- Queues, partitions and consumer groups
- Event time versus processing time
- Windowing and aggregation
- At-least-once and exactly-once delivery

# 3. Level classification

| Level | Capability |
|---|---|
| 1 Basic | Consume a topic and write an aggregate |
| 2 Intermediate | Watermarks, windows, lateness, exactly-once sinks |
| 3 Advanced | State size, rebalancing, multi-stream joins, backfill |
| 4 Expert | Engine-level contributions or new streaming models |

This skill is written at **level 2**.

# 4. Tools and dependencies

```
tools/stream.py    watermark, lateness, window assignment, consumer lag
tests/test_stream.py
```

Time arithmetic only. It does not run a stream processor; it answers the questions
that decide the processor's configuration.

# 5. Engineering methodology

1. **Choose the time domain**: event time for correctness, processing time for
   latency-only metrics.
2. **Set allowed lateness** from measured event delay, not from hope.
3. **Pick the window** from the question: tumbling for periods, sliding for
   moving averages, session for activity.
4. **Decide what happens to late events**: drop, side output or update.
5. **Make the sink idempotent or transactional**.
6. **Watch lag and state size**, not just throughput.

# 6. Practical implementation procedures

1. Compute the watermark from the maximum event time and allowed lateness:

   ```sh
   python3 tools/stream.py watermark --max-event-time 100 --allowed-lateness 5
   # watermark 95
   ```

2. Classify an event:

   ```sh
   python3 tools/stream.py late --event-time 90 --watermark 95
   # late
   ```

3. Assign windows:

   ```sh
   python3 tools/stream.py window --timestamp 17 --size 10 --slide 5
   # windows [10,20), [15,25)
   ```

4. Emit on watermark plus a trigger policy; state the policy.
5. Estimate consumer lag and drain time:

   ```sh
   python3 tools/stream.py lag --produced 10000 --consumed 9500 --rate 100
   # lag 500  drain 5.0s
   ```

6. Make the sink upsert on `(window, key)` so a replay is safe.

**Acceptance:** time domain and lateness policy stated, window semantics defined,
sink idempotent, lag monitored.

**Stop condition:** the required lateness window keeps unbounded state — stop and
change the window or the question. **Rollback:** replay from the last committed
offset into an idempotent sink.

# 7. Common mistakes and debugging

| Symptom | Cause | Fix |
|---|---|---|
| Count changes hours later | late events updating windows | define lateness and emit policy |
| Late events vanish | watermark too aggressive | raise allowed lateness |
| Duplicate rows on replay | non-idempotent sink | upsert on window+key |
| Windows never fire | no watermark progress (idle partition) | idle-source handling |
| Lag grows forever | consumer slower than input | scale partitions/consumers |
| State grows without bound | no retention | TTL on state, window cleanup |
| Order assumed globally | per-partition ordering only | key by entity |

# 8. Real-world examples

With a maximum event time of 100 and 5 units of allowed lateness, the watermark is
95; an event with event time 90 is late by 5. Whether it is dropped or sent to a
side output is a product decision, not an engine default — but it must be decided.

A sliding window of size 10 and slide 5 puts timestamp 17 in `[10,20)` and
`[15,25)`. The same event contributes to two aggregates, which is correct and
surprising if you expected tumbling windows.

# 9. Safety and reliability considerations

- Exactly-once needs a transactional or idempotent sink and a replayable source.
- Offset commits must follow the sink write, not precede it.
- Backpressure protects the consumer; dropping without a metric does not.
- State contains user data; retention and access apply.

# 10. Assessment and validation

- `python3 -m unittest discover -s tests` passes.
- Given a delay distribution, the learner chooses lateness and states the policy.
- A replay leaves the sink unchanged.

# 11. Sources and attribution

- Akidau et al., *The Dataflow Model* — event time, watermarks, triggers.
- Kleppmann, *Designing Data-Intensive Applications* — logs and streams.
- `de.pipelines-etl` — idempotency and orchestration.
- `cs.concurrency` — partitions and consumer groups.

# 12. Competency requirements for progression

- **L1:** consume and aggregate.
- **L2:** watermarks, windows, lateness, idempotent sinks.
- **L3:** state, rebalancing and multi-stream joins.
- **L4:** engine-level contributions.
