# Example: a 10 cm offset on the last pose

```sh
python3 tools/trajectory.py ate --gt "0,0;1,0;2,0" --est "0,0;1,0;2.1,0"
# RMSE  0.0577
# max   0.1000
```

```sh
python3 tools/trajectory.py rpe --gt "0,0;1,0;2,0" --est "0,0;1,0;2.1,0"
# RMSE  0.0707
```

ATE says the trajectory is within 5.8 cm on average; RPE says the last step alone
is 10 cm wrong. Together they distinguish "slightly off everywhere" from "one bad
step".

## A uniform scale error

If every step is 10% long, RPE rises steadily and ATE grows with distance — a
front-end scale/odometry problem, not a missed loop closure. That distinction is
the point of reporting both.
