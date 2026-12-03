# Procedure: improve performance

1. State the SLO: percentile, workload, duration.
2. Measure the baseline with a load generator that matches production.
3. Profile to find the largest attributable cost.
4. Model the ceiling: Amdahl for parallel code, USL for shared systems.
5. Check queueing at the target utilisation.
6. Make one change; re-measure under the same conditions.
7. Report delta, noise and the percentile affected.
8. Repeat until the SLO is met or the next cost exceeds its value.

**Acceptance:** baseline, profile, model and re-measurement recorded.

**Stop:** adding capacity reduces throughput.

**Rollback:** keep the previous build and baseline.
