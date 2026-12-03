# Procedure: specify a safety function

1. Identify the hazard and the task that exposes a person to it.
2. Apply the ISO 12100 order: eliminate, guard, warn, protect.
3. For each safety function, record S, F and P.
4. Derive the required PL with `tools/pl.py risk`.
5. Propose an architecture (Category, components, diagnostics).
6. Convert component life to an MTTFd band; estimate DCavg.
7. Check achieved versus required; record any gap.
8. Close the gap by architecture, not by wording.
9. Test normal operation and injected faults.
10. Record the rationale, the test evidence and the reviewer.

**Acceptance:** required PL, achieved PL and test evidence for every function.

**Stop:** required PL unreachable with the architecture.

**Rollback:** keep the previous validated function until the new one passes.
