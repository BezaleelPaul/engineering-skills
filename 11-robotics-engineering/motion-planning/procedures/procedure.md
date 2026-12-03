# Procedure: plan a path

1. Define the C-space and discretisation.
2. Mark start, goal and blocked cells; inflate for clearance.
3. Choose the heuristic for the connectivity.
4. Plan; check cost and expanded nodes.
5. Verify clearance on the real map.
6. Handle dynamic obstacles with replanning.
7. Record planner, cost and timing.

**Acceptance:** collision-free with clearance, cost/timing reported, planner choice
justified.

**Stop:** planning time over budget.

**Rollback:** keep the previous path until validated.
