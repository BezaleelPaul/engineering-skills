# References

- LaValle, *Planning Algorithms* — search, sampling, completeness.
- Choset et al., *Principles of Robot Motion* — practical planning.
- `rob.kinematics` — whether the path is feasible.
- `rob.slam` — the map being planned on.

## Tool limits

`astar.py` plans on a static 2D grid with no clearance model. High-dimensional,
kinodynamic or dynamic environments need RRT*, optimisation or receding-horizon
planning.
