# Fundamentals

## Configuration space

Every state the robot can be in, with blocked regions. Planning happens in
C-space; the grid is a discretisation of it.

## A*

```
f(n) = g(n) + h(n)
```

`g` is cost so far, `h` an estimate to the goal. An admissible heuristic never
overestimates; a consistent one never decreases by more than the step cost.

| Heuristic | Connectivity |
|---|---|
| Manhattan | 4-neighbour |
| Octile | 8-neighbour |

## Completeness vs optimality

- A*: complete and optimal on a finite graph with an admissible heuristic.
- RRT: probabilistically complete, not optimal.
- RRT*/PRM*: asymptotically optimal, slower.

## Corner cutting

A diagonal move between two blocked orthogonal cells is a collision for a
physical robot. Check both adjacent cells, not just the destination.

## Clearance

Inflate obstacles by the robot radius, or plan with a distance transform. A path
through free cells can still hit a wall.

## Dynamic worlds

Replan on change, or repair the path locally. Replanning every control cycle is
usually too slow; receding-horizon planning is the compromise.
