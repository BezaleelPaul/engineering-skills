---
name: gnc
description: Guide a vehicle to where it needs to be - navigation sensors and state estimation, proportional navigation and lead, autopilot loops and modes, and fault tolerance, with a runnable calculator. Use when an intercept misses, when guidance gain is guessed, or when the navigation source and the control loop are being confused.
origin: Engineering-Intelligence/engineering-skills
---

# 1. Definition and objectives

Guidance, navigation and control answer three questions: where am I, where should I
go, and how do I steer. This skill separates them and computes the guidance law.

Taxonomy subdomain: `aero.gnc` (prerequisites `aero.flight-dynamics`,
`rob.sensors-estimation`).

# 2. Prerequisite knowledge

- State estimation and Kalman filters
- Kinematics and dynamics
- Feedback control
- Sensor characteristics

# 3. Level classification

| Level | Capability |
|---|---|
| 1 Basic | Explain navigation, guidance and control |
| 2 Intermediate | PN guidance, lead angle, autopilot loop, sensor fusion |
| 3 Advanced | Integrated GNC with fault detection and redundancy |
| 4 Expert | New GNC architectures with measured performance |

This skill is written at **level 2**.

# 4. Tools and dependencies

```
tools/gnc.py    proportional navigation acceleration, lead angle
tests/test_gnc.py
```

Guidance arithmetic. Real GNC needs a filter, a control loop and a 6-DOF simulation;
the tool computes the law and the intercept geometry.

# 5. Engineering methodology

1. **Separation of concerns**: navigation estimates, guidance commands, control
   actuates.
2. **Compute the guidance command** from the geometry and the law.
3. **Check saturation**: the command must be achievable.
4. **Close the loop** with adequate bandwidth and margin.
5. **Detect faults** and reconfigure.

# 6. Practical implementation procedures

1. Proportional navigation:

   ```sh
   python3 tools/gnc.py pn --n 4 --closing 500 --los-rate 0.01
   # acceleration 20.00 m/s2
   ```

2. Lead angle:

   ```sh
   python3 tools/gnc.py lead --v-target 200 --v-missile 600
   # lead angle 19.47 deg
   ```

3. Check the acceleration against the vehicle limit.
4. Tune the autopilot inner loop before the guidance gain.
5. Fuse sensors with the filter from `rob.sensors-estimation`; monitor innovation.
6. Simulate the full loop, then flight-test.

**Acceptance:** guidance law and command computed, saturation checked, loop and
estimation verified.

**Stop condition:** the required acceleration exceeds the vehicle capability — stop
and change the intercept geometry or the vehicle. **Rollback:** keep the previous
guidance law until simulated and tested.

# 7. Common mistakes and debugging

| Symptom | Cause | Fix |
|---|---|---|
| Miss grows at the end | too little guidance gain | increase N or bandwidth |
| Oscillation in the loop | guidance and autopilot coupled | separate time scales |
| Command saturates | geometry impossible | change intercept |
| Navigation drift | filter model wrong | tune Q/R, check sensors |
| Fault not detected | no innovation monitor | residual test |
| Works in sim, fails in flight | unmodelled lag/noise | include them |

# 8. Real-world examples

`N = 4`, closing velocity 500 m/s, line-of-sight rate 0.01 rad/s gives 20 m/s² of
lateral acceleration. If the vehicle can only produce 15 m/s², the intercept is not
achievable with that geometry — the answer is a different launch or a faster vehicle,
not a larger gain.

A target at 200 m/s against a 600 m/s missile needs a 19.5° lead angle for a
collision triangle. Flying at the target instead of the lead point produces a
tail-chase and a miss.

# 9. Safety and reliability considerations

- Navigation failure must be detectable; a silent wrong state is worse than a loss.
- Guidance commands need limits and envelope protection.
- Redundancy must avoid common cause (same sensor, same power).
- Flight-test with geofencing and independent termination.

# 10. Assessment and validation

- `python3 -m unittest discover -s tests` passes.
- Given a geometry, the learner computes the guidance command and checks saturation.
- A 6-DOF simulation and flight test confirm the intercept.

# 11. Sources and attribution

- Zarchan, *Tactical and Strategic Missile Guidance* — PN and intercept.
- `rob.sensors-estimation` — the filter.
- `rob.dynamics-control` — the loop.
- `aero.flight-dynamics` — the vehicle.

# 12. Competency requirements for progression

- **L1:** the three functions.
- **L2:** PN, lead, loop, fusion.
- **L3:** integrated GNC with fault detection.
- **L4:** architectures with measured performance.
