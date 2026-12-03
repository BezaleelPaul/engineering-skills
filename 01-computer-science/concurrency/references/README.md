# References

- Herlihy & Shavit, *The Art of Multiprocessor Programming* — linearisability,
  progress conditions, lock ordering.
- Goetz et al., *Java Concurrency in Practice* — the practical rules; most apply
  to any language with shared memory.
- Python `threading` documentation — `Lock`, `RLock`, `Condition`, `Queue`.
- ThreadSanitizer / Go race detector — the dynamic complement to this static
  ordering check.

## Scope

This skill reasons about explicit locks and shared state. Actor models, STM and
lock-free algorithms are level-3 material; they need their own progress
arguments, not a lock order.
