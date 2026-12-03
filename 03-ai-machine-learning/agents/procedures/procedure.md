# Procedure: build and evaluate an agent

1. Write the task as an expected trajectory.
2. Define each tool: name, schema, units, side effects, permission.
3. Set budgets: steps, time, cost.
4. Implement the harness: validate calls, execute, log, enforce stop.
5. Run fixtures, including a loop and an over-budget case.
6. Score trajectories: exact, P/R/F1, loops, budget.
7. Fix the top failure mode (loop → dedupe; omission → description; premature →
   require evidence).
8. Re-run the fixture suite after every prompt or tool change.
9. Test an injection through tool output.

**Acceptance:** bounded loop, permissions at the boundary, scored fixtures.

**Stop:** budget exhausted → structured failure, never a fabricated answer.

**Rollback:** keep the previous prompt/tool set until the suite passes.
