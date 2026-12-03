# Procedure: evidence-first debugging

1. Capture the failure (command, input, env, time).
2. If intermittent, stabilise: seed, freeze clock, pin threads.
3. Triage logs into signatures (`tools/log_triage.py`).
4. State one hypothesis and the observation that would falsify it.
5. Run the smallest experiment; record the result.
6. Bisect if commits are the variable.
7. Write a regression test that fails on the old code.
8. Fix the cause; verify the test; note the detection gap.

**Acceptance:** reproduction, hypothesis trail, regression test, root cause.

**Stop:** cannot reproduce -> add non-intrusive instrumentation and retry.

**Rollback:** preserve the failing artifact until the regression test exists.
