# Procedure: analyse a performance claim

1. State the workload, the metric and the configuration.
2. Decompose time into instructions, CPI and clock.
3. Check whether the workload is compute- or memory-bound.
4. Apply the change to one term; estimate the others.
5. Validate on a representative benchmark, repeated.
6. Report median, tail and run-to-run spread.
7. Keep the configuration and the results together.

**Acceptance:** workload stated, time decomposed, change measured.

**Stop:** the effect is below run-to-run noise.

**Rollback:** keep the previous configuration and results.
