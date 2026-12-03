---
name: operations-research
description: Solve resource-allocation problems exactly when they are small - assignment, knapsack, linear models and scheduling, with a runnable optimiser. Use when matching people to jobs, loading a capacity, or explaining why the greedy answer is not optimal.
origin: Engineering-Intelligence/engineering-skills
---

# 1. Definition and objectives

Operations research is the mathematics of allocation under constraints. This skill
solves small instances exactly, so the answer can be checked against intuition and
the model can be validated before it is scaled.

Taxonomy subdomain: `ind.operations-research` (prerequisites `res.statistics`,
`cs.algorithms`).

# 2. Prerequisite knowledge

- Sets, permutations and counting
- Linear constraints and objective functions
- Computational complexity
- Basic probability for stochastic models

# 3. Level classification

| Level | Capability |
|---|---|
| 1 Basic | Solve an assignment or knapsack by hand and explain the objective |
| 2 Intermediate | Formulate and solve small models; validate against reality |
| 3 Advanced | Large-scale LP/MIP, stochastic and simulation-optimisation |
| 4 Expert | New models or solvers with measured decision quality |

This skill is written at **level 2**.

# 4. Tools and dependencies

```
tools/or.py    exact assignment (≤8 rows) and 0/1 knapsack by DP
tests/test_or.py
```

Exact but small. Real problems need a solver and a modelling language; the small
version is for checking the formulation and the intuition.

# 5. Engineering methodology

1. **Write the decision variables** and what they mean physically.
2. **Write the objective** in the units that matter (cost, time, risk).
3. **Write the constraints** and check they are not already violated by the data.
4. **Solve a small instance** and inspect the answer.
5. **Validate the model** with a person who knows the operation.
6. **Scale** only after the small model is trusted.

# 6. Practical implementation procedures

1. Assignment:

   ```sh
   python3 tools/or.py assign --cost "9,2,7;6,4,3;5,8,1"
   # total cost 9
   # row 1 -> column 2, row 2 -> column 1, row 3 -> column 3
   ```

2. Knapsack:

   ```sh
   python3 tools/or.py knapsack --capacity 10 --items "5:10,4:40,6:30,3:50"
   # value 90  weight 7/10
   ```

3. Check the answer by hand on one row; a model that is wrong at this size is
   wrong at every size.
4. Compare with the greedy heuristic; the gap is the value of optimisation.
5. State the assumptions (linearity, independence, deterministic data).
6. Scale with a solver and a sensitivity analysis.

**Acceptance:** variables, objective and constraints stated; small instance solved
and checked; assumptions and sensitivity reported.

**Stop condition:** the model's assumptions do not match the operation — stop and
fix the model; a fast answer to the wrong problem is worse than a slow one.
**Rollback:** keep the previous plan and the model that produced it.

# 7. Common mistakes and debugging

| Symptom | Cause | Fix |
|---|---|---|
| Greedy looks optimal | small instance luck | solve exactly, compare |
| Answer uses impossible pairings | missing constraint | add the constraint |
| Objective improves, operation worse | proxy objective | validate with the owner |
| Model fragile to small data change | over-tuned to one instance | sensitivity analysis |
| Solver says infeasible | contradictory constraints | check the data first |
| Optimal but unfair | unmodelled equity constraint | add the policy constraint |

# 8. Real-world examples

Assigning three people to three jobs with cost matrix

```
9 2 7
6 4 3
5 8 1
```

has an optimal total of 9 (2 + 6 + 1). A greedy "best for row 1, then row 2" gives
2 + 4 + 1 = 7 for rows 1–2 and leaves 5 for row 3 → 12. Greedy is not optimal, and
the gap is the value of solving the assignment properly.

A knapsack of capacity 10 with items `(5,10), (4,40), (6,30), (3,50)` takes the
4 and 3 kg items for 90, not the 6 kg item for 30. The DP finds it; the
value-per-kg heuristic would too here, but not in general.

# 9. Safety and reliability considerations

- Optimisation can concentrate risk (one supplier, one route); model the
  resilience constraint.
- Human schedules need fairness and fatigue constraints, not just cost.
- Data errors propagate into the optimum; validate inputs.
- Keep the model and the data version with the decision.

# 10. Assessment and validation

- `python3 -m unittest discover -s tests` passes.
- Given a problem, the learner formulates it, solves a small case and checks it.
- The operation owner confirms the answer is feasible and sensible.

# 11. Sources and attribution

- Hillier & Lieberman, *Introduction to Operations Research* — models and methods.
- Bertsimas & Tsitsiklis, *Introduction to Linear Optimization*.
- `cs.algorithms` — DP and complexity.
- `res.statistics` — stochastic inputs.

# 12. Competency requirements for progression

- **L1:** solve and explain a small assignment.
- **L2:** formulate, solve small, validate.
- **L3:** large-scale LP/MIP and stochastic optimisation.
- **L4:** new models with measured decision quality.
