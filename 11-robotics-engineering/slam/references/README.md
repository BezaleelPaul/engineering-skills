# References

- Thrun, Burgard & Fox, *Probabilistic Robotics* — SLAM foundations.
- ORB-SLAM3 repository — a reference visual/visual-inertial system.
- `rob.sensors-estimation` — the filter inside the front end.
- `rob.motion-planning` — consuming the map.

## Tool limits

`trajectory.py` computes ATE/RPE on equal-length 2D trajectories without
alignment. Real evaluation aligns frames/scale first, often with Umeyama.
