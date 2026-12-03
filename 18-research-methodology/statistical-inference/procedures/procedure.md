# Procedure: a defensible comparison

1. Write the decision and the primary metric.
2. State the smallest effect that would change the decision.
3. Choose alpha and power; justify any deviation from 0.05/0.8.
4. Compute n with `tools/power.py`; if n is capped, compute the MDE instead.
5. Pre-register the analysis (test, exclusions, stopping rule).
6. Randomise the unit of assignment; verify no contamination between groups.
7. Collect the planned n; check sample-ratio mismatch.
8. Analyse once with the planned test; compute effect size and 95% CI.
9. Report: n, effect, CI, test, decision, limitations.

**Acceptance:** a reader can reproduce the sample size and the decision from the
report, and the CI is consistent with the stated decision.

**Stop:** if the CI spans both "no effect" and "effect worth acting on", report
inconclusive and stop.

**Rollback:** if the design was violated (peeking, contamination, wrong unit),
discard the result rather than reinterpret it.

**Never:** change the primary metric after seeing results.
