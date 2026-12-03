---
name: human-factors
description: Design interfaces and procedures around how people actually fail - task analysis, error taxonomy (slips vs mistakes), workload, usability testing and safety-critical HMI, with a runnable task-success calculator. Use when designing an operator interface, writing a procedure, or explaining why trained users still make errors.
origin: Engineering-Intelligence/engineering-skills
---

# 1. Definition and objectives

Human error is usually a design property, not a character flaw. This skill models
the task, quantifies success, and changes the design so the likely error is
impossible or obvious.

Taxonomy subdomain: `xd.human-factors` (prerequisite `res.statistics`).

# 2. Prerequisite knowledge

- Perception, attention and memory limits
- Slips (execution) vs mistakes (intention)
- Workload and vigilance
- Task analysis and usability testing

# 3. Level classification

| Level | Capability |
|---|---|
| 1 Basic | Explain a slip and a mistake with an example |
| 2 Intermediate | Analyse a task, estimate success, test an interface, redesign |
| 3 Advanced | Safety-critical HMI, human reliability analysis, workload validation |
| 4 Expert | New methods or standards adopted in an industry |

This skill is written at **level 2**.

# 4. Tools and dependencies

```
tools/usability.py    task success from per-step error rates; design comparison
tests/test_usability.py
```

Independent-step model: `P(success) = Π(1 − p_i)`. Real tasks have correlated
errors; use the model to rank steps, not to certify a system.

# 5. Engineering methodology

1. **Write the task as steps** with the information and action at each.
2. **Classify likely errors**: perception, memory, slip, mistake.
3. **Estimate per-step error** from observation or published data, not intuition.
4. **Find the weakest step**; fix that one first.
5. **Test with real users** on realistic tasks; measure completion and time.
6. **Design for recovery**: confirmation, undo, clear state.

# 6. Practical implementation procedures

1. Decompose the task into steps with observable endpoints.
2. Estimate each step's error rate (observation, test, or literature).
3. Compute overall success:

   ```sh
   python3 tools/usability.py task --step 0.01 --step 0.02 --step 0.005
   # success 0.9653 (34.7 failures per 1000)
   # weakest step 2 at 0.020
   ```

4. Redesign the weakest step; compare:

   ```sh
   python3 tools/usability.py compare --a 0.01,0.02 --b 0.005,0.01
   # improvement +0.0148
   ```

5. Run a five-user usability test with realistic tasks; record failures and
   recovery paths.
6. Re-estimate; iterate.

**Acceptance:** task steps documented, weakest step identified, redesign measured,
users tested on realistic tasks.

**Stop condition:** the task is safety-critical and the failure mode is not
recoverable — stop and redesign for fail-safe, not training. **Rollback:** keep
the previous interface until the new one is tested.

# 7. Common mistakes and debugging

| Symptom | Cause | Fix |
|---|---|---|
| "User error" blamed | design not analysed | task analysis and redesign |
| More training as the fix | error is a design property | mistake-proof the step |
| Test with colleagues | expert bias | test with target users |
| Success measured by opinion | no task metric | completion, time, errors |
| Confirmation dialogs everywhere | alert fatigue | confirm only destructive, rare actions |
| Ignored recovery | no undo | add undo/clear state |

# 8. Real-world examples

Five steps with error rates 1%, 2%, 0.5%:

```
success 0.9653  → 34.7 failures per 1000 tasks
weakest step 2 at 0.020
```

Improving step 2 from 2% to 0.5% raises success to ~0.98 — a 40% reduction in
failures from one change. Improving a 0.5% step instead would barely move the
number. The model's value is ranking, not precision.

# 9. Safety and reliability considerations

- Safety-critical interfaces need fail-safe defaults, not confirmation dialogs.
- Alarm flood is a design failure; prioritise and suppress.
- Fatigue and shift work degrade performance; test under realistic workload.
- Accessibility is human factors: keyboard, contrast, screen reader.

# 10. Assessment and validation

- `python3 -m unittest discover -s tests` passes.
- Given a task, the learner identifies the weakest step and proposes a measured
  redesign.
- Five target users complete realistic tasks with recorded failures.

# 11. Sources and attribution

- Norman, *The Design of Everyday Things* — affordances, slips, mistakes.
- ISO 9241 — ergonomics of human-system interaction.
- Sanders & McCormick, *Human Factors in Engineering and Design*.

# 12. Competency requirements for progression

- **L1:** explain slips and mistakes.
- **L2:** task analysis, error estimate, usability test.
- **L3:** safety-critical HMI and human reliability analysis.
- **L4:** methods adopted in an industry.
