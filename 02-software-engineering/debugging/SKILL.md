---
name: debugging
description: Diagnose failures from evidence instead of guesses - reproduce, stabilise, bisect, then form and falsify one hypothesis at a time, with log triage that groups error variants into ranked signatures. Use when a bug is intermittent, a production incident needs a cause, a log is too noisy to read, or a fix keeps not working.
origin: Engineering-Intelligence/engineering-skills
---

# 1. Definition and objectives

Debugging is hypothesis testing under time pressure. This skill makes it
disciplined: reproduce, narrow, falsify, fix the cause, and leave a test that
would have caught it.

Taxonomy subdomain: `se.debugging` (prerequisite `se.testing`).

# 2. Prerequisite knowledge

- Reading stack traces and logs
- Debuggers, breakpoints, watch expressions
- Version control bisect
- The system's observability: logs, metrics, traces

# 3. Level classification

| Level | Capability |
|---|---|
| 1 Basic | Reproduce a bug and locate the failing line with a debugger or logs |
| 2 Intermediate | Bisect, falsify hypotheses, isolate environment/data/concurrency causes |
| 3 Advanced | Diagnose production incidents from partial evidence; design observability |
| 4 Expert | Debugging methodology or tooling with measured MTTR impact |

This skill is written at **level 2**.

# 4. Tools and dependencies

```
tools/log_triage.py    normalises volatile tokens, ranks error signatures
tests/test_log_triage.py
```

`log_triage.py` groups variants of the same failure so frequency is visible. It
does not parse log formats beyond severity tokens; pair it with the system's
structured logs.

# 5. Engineering methodology

1. **Reproduce before theorising.** If you cannot reproduce, you are guessing.
2. **Stabilise the failure** (freeze time, seed randomness, pin threads).
3. **Narrow the space**: bisect commits, inputs, or components.
4. **One hypothesis at a time**, stated so it can be falsified.
5. **Follow the evidence**: logs, traces, metrics, then code.
6. **Fix the cause**, then add the regression test before closing.

# 6. Practical implementation procedures

1. Capture the failure: exact command, input, environment, timestamp.
2. Triage the logs into signatures:

   ```sh
   python3 tools/log_triage.py scan app.log --top 5
   # 4 error line(s), 2 signature(s)
   #   x3  lines 2-6  ERROR request failed for order <n> path=<path>
   #   x1  lines 5-5  FATAL database connection refused at <ip>:<n>
   ```

3. Write the leading hypothesis and the observation that would disprove it.
4. Run the smallest experiment; record the result.
5. If commits are the variable, `git bisect`.
6. Once the cause is found, write a test that fails on the old code.
7. Fix, verify, and note the detection gap that let it ship.

**Acceptance:** a reproducible case, a falsified/confirmed hypothesis trail, a
regression test that fails before the fix, and a stated root cause.

**Stop condition:** the bug disappears under observation (Heisenbug) — stop and
add instrumentation that does not change timing, then reproduce again.
**Rollback:** keep the failing artifact/log; do not clean up evidence until the
regression test exists.

# 7. Common mistakes and debugging

| Symptom | Cause | Fix |
|---|---|---|
| Fix didn't work, twice | no hypothesis, just edits | state and falsify one cause |
| Cannot reproduce | environment or timing | capture env, seed, isolate |
| Log too noisy | no signatures | normalise and rank |
| Works on your machine | undeclared dependency | pin versions, containerise |
| Bug returns | no regression test | add one that fails on the old code |
| Blamed the last change | correlation, not cause | bisect or revert-test |

# 8. Real-world examples

Three order failures plus one database failure in a log:

```sh
python3 tools/log_triage.py scan app.log
# x3  ERROR request failed for order <n> path=<path>
# x1  FATAL database connection refused at <ip>:<n>
```

The ranking changes the question: the repeated signature is the one to explain
first, and the single FATAL is likely the root cause of the three. Reading the
raw log line by line hides that relationship.

# 9. Safety and reliability considerations

- Production debugging is read-only until you have a rollback.
- Do not add logging that prints secrets or personal data.
- Preserve evidence: the failing request, the build hash, the timing.
- A workaround is a decision with a cost; record it and the follow-up.

# 10. Assessment and validation

- `python3 -m unittest discover -s tests` passes.
- Given a failing scenario, the learner produces a reproduction, a hypothesis
  trail, and a regression test.
- A reviewer can rerun the reproduction and see the same failure.

# 11. Sources and attribution

- Agans, *Debugging: The 9 Indispensable Rules* — the methodology.
- Google SRE Book — incident diagnosis and observability.
- Python `logging` and `traceback` documentation — the data this skill triages.

# 12. Competency requirements for progression

- **L1:** reproduce and locate with a debugger.
- **L2:** bisect, falsify, and add a regression test.
- **L3:** partial-evidence incident diagnosis and observability design.
- **L4:** methodology or tooling with measured MTTR improvement.
