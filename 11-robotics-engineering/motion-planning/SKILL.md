---
name: motion-planning
description: Find a feasible path and know when it is good - configuration space, grid A*, RRT, completeness versus optimality, and dynamic replanning, with a runnable planner. Use when routing a robot or vehicle, choosing a planner, or explaining why A* is too slow in high dimensions.
origin: Engineering-Intelligence/engineering-skills
---

# 1. Definition and objectives

Planning is search plus a model of what is possible. This skill makes the
trade-offs explicit: optimal but slow, or fast but probabilistically complete.

Taxonomy subdomain: `rob.motion-planning` (prerequisites `cs.algorithms`,
`rob.kinematics`).

# 2. Prerequisite knowledge

- Graphs, heuristics and search
- Configuration space and obstacles
- Sampling and probability
- Kinematics for non-holonomic robots

# 3. Level classification

| Level | Capability |
|---|---|
| 1 Basic | Plan on a grid with A* and explain the heuristic |
| 2 Intermediate | Choose A* vs RRT, handle dynamic obstacles, evaluate cost |
| 3 Advanced | Kinodynamic planning, optimisation under constraints |
| 4 Expert | New planners or benchmarks with demonstrated gains |

This skill is written at **level 2**.

# 4. Tools and dependencies

```
tools/astar.py    grid A* with 4/8 connectivity and corner safety
tests/test_astar.py
```

2D grid only. The procedure explains where it stops being the right tool.

# 5. Engineering methodology

1. **Model the configuration space**: what is a state, what is blocked.
2. **Choose by dimension**: A* on a grid; RRT for high-dimensional arms.
3. **Check the heuristic**: admissible and consistent, or the cost is wrong.
4. **Respect corner-cutting**: a diagonal through blocked cells is a collision.
5. **Replan or repair** when the world changes.

# 6. Practical implementation procedures

1. Encode the grid with start, goal and obstacles.
2. Plan:

   ```sh
   python3 tools/astar.py plan --grid "S..\n..#\n..G"
   # cost 4.0000, nodes expanded 7
   # (0,0) -> (0,1) -> (1,1) -> (2,1) -> (2,2)
   ```

3. Check the path against the real clearance, not just cell occupancy.
4. For 6-DOF or continuous spaces, use RRT*/PRM instead.
5. On failure, report "no path" with the explored region, not a silent stop.
6. Measure planning time and path cost on representative maps.

**Acceptance:** path is collision-free with clearance, cost and expanded nodes
reported, planner choice justified.

**Stop condition:** planning time exceeds the control budget — stop and switch to
a faster/receding-horizon planner. **Rollback:** keep the previous path until the
new one is validated.

# 7. Common mistakes and debugging

| Symptom | Cause | Fix |
|---|---|---|
| Path clips a corner | diagonal through blocked cells | corner-cutting check |
| Suboptimal path | inadmissible heuristic | use Manhattan/octile correctly |
| A* too slow | large grid or high dimension | RRT/PRM or hierarchical planning |
| No path on a passable map | rasterisation too coarse | finer grid or clearance map |
| Robot hits an obstacle | path ignores robot radius | inflate obstacles |
| Replans every cycle | static plan on dynamic world | receding horizon |

# 8. Real-world examples

```
S..
..#
..G
```

A 4-connected A* returns cost 4 through `(0,1),(1,1),(2,1)`; the diagonal route
would cut the corner at `(1,2)`/`(0,2)` and is rejected. With 8-connectivity and
corner safety, the planner takes a diagonal only when both adjacent cells are
free — the difference between a demo and a robot that scrapes a wall.

# 9. Safety and reliability considerations

- Inflate obstacles by the robot's radius; a cell-level path is not clearances.
- A planner failure must stop the robot, not continue on a stale path.
- Dynamic obstacles need replanning and a safe stop.
- Validate the path with the real controller, not just the map.

# 10. Assessment and validation

- `python3 -m unittest discover -s tests` passes.
- Given a map, the learner produces a collision-free path, states cost and
  explains the planner choice.
- A clearance check confirms the path is drivable.

# 11. Sources and attribution

- LaValle, *Planning Algorithms* — search, sampling, completeness.
- Choset et al., *Principles of Robot Motion* — motion planning practice.
- `rob.kinematics` — feasibility of the path for the robot.

# 12. Competency requirements for progression

- **L1:** grid A* with an admissible heuristic.
- **L2:** planner selection and dynamic replanning.
- **L3:** kinodynamic and optimised planning.
- **L4:** new planners or benchmarks.
