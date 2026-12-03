# Example: a detour around a wall

```sh
python3 tools/astar.py plan --grid "S..\n..#\n..G"
# cost 4.0000  nodes expanded 7
# (0,0) -> (0,1) -> (1,1) -> (2,1) -> (2,2)
```

The direct route is blocked at `(1,2)`, so the planner goes around it with the
same Manhattan cost.

## Diagonal, with corner safety

```sh
python3 tools/astar.py plan --grid "S#\n#G" --diagonal
# no path
```

The only diagonal would squeeze between two blocked cells. A planner without the
corner check returns a path; the robot would hit the wall.

## No path is a result

`no path (expanded N nodes)` is information: the map is disconnected or the
discretisation is too coarse. Returning a straight line "close enough" is not
planning.
