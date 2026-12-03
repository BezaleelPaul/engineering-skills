# Procedure: analyse a memory hierarchy

1. Measure hit rates, miss rates and stall cycles with counters.
2. Compute AMAT for the current hierarchy.
3. Classify misses: compulsory, capacity, conflict or coherence.
4. Fix the dominant class: prefetch, locality, associativity or partitioning.
5. Check bandwidth separately: bytes per second versus peak.
6. Change one thing; recompute AMAT and re-measure.
7. Record the configuration and counters.

**Acceptance:** AMAT computed, miss class named, change measured.

**Stop:** bandwidth-bound at peak.

**Rollback:** keep the previous configuration and counters.
