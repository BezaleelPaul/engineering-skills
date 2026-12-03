# Procedure: integrate a mechatronic loop

1. Compute the required control period.
2. List latency for sense, compute, drive and actuation.
3. Check the budget with margin.
4. Measure jitter with a scope.
5. Fix grounding and supply issues before tuning.
6. Define watchdog and safe state.
7. Test the integrated device under load.

**Acceptance:** budget met with margin, jitter measured, safe state verified.

**Stop:** worst-case latency exceeds the period.

**Rollback:** restore the last known-good integration.
