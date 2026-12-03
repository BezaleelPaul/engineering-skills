---
name: agents
description: Build and evaluate a tool-using agent - tool schemas and permissions, plan/act/observe loops, step budgets and stopping conditions, and trajectory scoring for loops and extra calls, with a runnable evaluator. Use when an agent loops, calls the wrong tool, or when a "works" demo needs a measurable pass rate.
origin: Engineering-Intelligence/engineering-skills
---

# 1. Definition and objectives

An agent is a loop with tools and a stop condition. Most agent failures are
visible in the trajectory: a repeated call, a missing step, an answer before the
evidence. This skill makes the trajectory the unit of evaluation.

Taxonomy subdomain: `ai.agents` (prerequisites `ai.nlp-llms`, `se.testing`).

# 2. Prerequisite knowledge

- Tool/function calling and JSON schemas
- Prompting and context management
- Testing and test doubles
- Permissions and least privilege

# 3. Level classification

| Level | Capability |
|---|---|
| 1 Basic | Define a tool and run a single call |
| 2 Intermediate | Build a plan/act loop; bound it; score trajectories |
| 3 Advanced | Multi-agent or long-horizon tasks with recovery and guardrails |
| 4 Expert | Agent architectures or benchmarks with measured task gains |

This skill is written at **level 2**.

# 4. Tools and dependencies

```
tools/traj.py    exact match, step precision/recall/F1, loop and budget checks
tests/test_traj.py
```

Trajectory scoring only. It does not call a model; it grades the steps a model (or
a fixture) produced.

# 5. Engineering methodology

1. **Write the tool contract**: name, arguments, side effects, permissions.
2. **Define success as a trajectory**, not just a final string.
3. **Bound the loop**: max steps, timeout, cost budget.
4. **Make stopping explicit**: done, failed, or out of budget.
5. **Log every step** with inputs and outputs.
6. **Evaluate on fixtures and live runs**, including failure cases.

# 6. Practical implementation procedures

1. Enumerate the expected trajectory for a task:

   ```
   search → calc → answer
   ```

2. Run the agent with a budget and record the actual steps.
3. Score it:

   ```sh
   python3 tools/traj.py eval --expected "search,calc,answer" \
     --actual "search,calc,calc,answer"
   # exact False  P 0.75  R 1.00  F1 0.86
   # steps 4/3  loops 1  extra 1
   ```

4. A loop or extra call is a design finding: add a dedupe guard, a stop rule, or
   a clearer tool description.
5. Enforce permissions at the tool boundary, not in the prompt.
6. Re-run the fixture suite after every prompt or tool change.

**Acceptance:** tools have schemas and permissions, the loop is bounded, and
trajectories are scored on a fixture set including a failure case.

**Stop condition:** the agent exceeds its step or cost budget — stop and return a
structured failure, never a fabricated answer. **Rollback:** keep the previous
prompt/tool set until the new one passes the trajectory suite.

# 7. Common mistakes and debugging

| Symptom | Cause | Fix |
|---|---|---|
| Repeats the same call | no state or dedupe | cache results, add a seen-set |
| Never stops | no budget or stop rule | max steps and explicit done |
| Answers without evidence | reward for finishing | require a citation step |
| Wrong tool chosen | vague description | precise names and schemas |
| Extra calls inflate cost | no efficiency metric | score steps, not only success |
| Destructive action approved | permission in the prompt | enforce at the boundary |
| Regression after prompt edit | no fixture suite | keep trajectory tests |

# 8. Real-world examples

Expected `search → calc → answer`, actual `search → calc → calc → answer`:

```
exact False   P 0.75   R 1.00   F1 0.86
steps 4/3     loops 1  extra 1
```

The answer may be correct, and the trajectory is still wrong: one duplicated call,
one wasted step, and a hint that the agent does not track what it already knows.
Scoring only the final answer would hide both.

## Budget as a stop condition

With `--budget 3` the same run reports `over budget`. The correct behaviour on
exhaustion is a structured failure naming the missing step, not a guess.

# 9. Safety and reliability considerations

- Tools with side effects need human approval or a dry-run mode.
- Treat tool output as untrusted input; it can carry injected instructions.
- Bound cost and time; an unbounded loop is an outage.
- Log trajectories with inputs so a failure can be replayed.

# 10. Assessment and validation

- `python3 -m unittest discover -s tests` passes.
- Given a task, the learner writes the expected trajectory and scores a run.
- A failure case (loop, missing step, over budget) is detected and explained.

# 11. Sources and attribution

- Yao et al., *ReAct* — reasoning and acting with tools.
- Anthropic, *Building effective agents* — workflow versus agent patterns.
- `ai.nlp-llms` — the model driving the loop.
- `se.testing` — fixtures and regression discipline.

# 12. Competency requirements for progression

- **L1:** define and call one tool.
- **L2:** bounded loop, trajectory scoring, permissions.
- **L3:** long-horizon tasks with recovery and guardrails.
- **L4:** architectures or benchmarks with measured gains.
