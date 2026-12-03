# Procedure: reason about a core's CPI

1. Profile the workload; identify data, control and memory stalls.
2. Estimate stall rates and costs from counters or a model.
3. Compute effective CPI.
4. Compare with the ideal for the issue width.
5. Change one mitigation and recompute.
6. Measure on the target with hardware counters.
7. Check power and thermal cost of the change.
8. Record the configuration and counters.

**Acceptance:** stall sources named, CPI computed, counters confirm.

**Stop:** a deeper pipeline costs more than it gains for this workload.

**Rollback:** keep the previous configuration.
