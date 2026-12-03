# References

- Akidau et al., *The Dataflow Model* — the canonical event-time paper.
- Kleppmann, *Designing Data-Intensive Applications* — logs and processing.
- Flink / Beam documentation — watermarks, triggers, state.
- `de.pipelines-etl` — idempotency and backfills.
- `cs.concurrency` — partitions and consumer groups.

## Tool limits

`stream.py` computes a watermark, lateness, window membership and consumer lag. It
does not run a processor, model out-of-order arrivals, or estimate state size. The
configuration decisions are the deliverable; the tool makes their arithmetic
checkable.
