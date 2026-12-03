# Procedure: configure a stream

1. Choose event time or processing time for each metric.
2. Measure event delay; set allowed lateness above a stated percentile.
3. Choose the window type and size from the question.
4. State the trigger and emission policy (early, final, late updates).
5. Decide what happens to late events.
6. Make the sink idempotent: upsert on window + key.
7. Commit offsets after the sink write.
8. Set state TTL and cleanup.
9. Monitor lag, late-event count and state size.

**Acceptance:** time domain and lateness stated, window semantics documented, sink
idempotent, lag monitored.

**Stop:** required lateness keeps unbounded state.

**Rollback:** replay from the last committed offset into an idempotent sink.
