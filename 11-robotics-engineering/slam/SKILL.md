---
name: slam
description: Evaluate and sanity-check SLAM results - mapping versus localisation, loop closure and drift, ATE/RPE metrics and failure modes, with a runnable trajectory evaluator. Use when comparing a SLAM run with ground truth, explaining drift, or deciding whether a map is good enough to navigate on.
origin: Engineering-Intelligence/engineering-skills
---

# 1. Definition and objectives

SLAM produces a map and a trajectory that are only as good as their error. This
skill measures that error and separates a bad run from a bad evaluation.

Taxonomy subdomain: `rob.slam` (prerequisites `rob.sensors-estimation`,
`cs.algorithms`).

# 2. Prerequisite knowledge

- Sensor models and scan matching
- Graph optimisation basics
- Frames and trajectory alignment
- Drift and loop closure

# 3. Level classification

| Level | Capability |
|---|---|
| 1 Basic | Explain mapping vs localisation and what loop closure does |
| 2 Intermediate | Run a SLAM system, evaluate ATE/RPE, diagnose drift |
| 3 Advanced | Design SLAM for a sensor suite; handle scale, dynamics, failure |
| 4 Expert | New SLAM algorithms or benchmarks with published gains |

This skill is written at **level 2**.

# 4. Tools and dependencies

```
tools/trajectory.py    ATE and RPE from two 2D trajectories
tests/test_trajectory.py
```

Evaluation only. Running a SLAM system needs the system and its data; this tool
answers "how wrong was it".

# 5. Engineering methodology

1. **Define the question**: map accuracy, localisation accuracy, or both.
2. **Align fairly** before comparing: same frame, same scale, same time base.
3. **Report ATE and RPE**, not one number.
4. **Separate front-end failures** (tracking lost) from **back-end drift**
   (loop closure missed).
5. **Test on more than one sequence**; one good run is an anecdote.

# 6. Practical implementation procedures

1. Record the estimated trajectory and ground truth in the same frame.
2. Compute ATE:

   ```sh
   python3 tools/trajectory.py ate --gt "0,0;1,0;2,0" --est "0,0;1,0;2.1,0"
   # RMSE 0.0577
   ```

3. Compute RPE to catch scale drift:

   ```sh
   python3 tools/trajectory.py rpe --gt "0,0;1,0;2,0" --est "0,0;1.1,0;2.2,0"
   ```

4. If ATE is large but RPE is small, suspect a global offset or a missed loop
   closure; if both are large, the front end is drifting.
5. Repeat on a second sequence and record the sensor suite.

**Acceptance:** aligned comparison, ATE and RPE reported, failure mode named.

**Stop condition:** the evaluation requires aligning with ground truth that is
itself unknown — stop and use a surveyed dataset. **Rollback:** keep the raw
trajectories and the parameters used.

# 7. Common mistakes and debugging

| Symptom | Cause | Fix |
|---|---|---|
| ATE huge, map looks right | frame/offset mismatch | align frames first |
| Drift only after a turn | missed loop closure | check loop detection |
| Scale wrong | monocular scale ambiguity | use stereo/IMU or align scale |
| Tracking lost in a corridor | few features | add sensor or constrain motion |
| Good on one sequence | overfitting parameters | test multiple sequences |
| Metrics improve, map unusable | metric mismatch with task | evaluate the task metric |

# 8. Real-world examples

Ground truth `(0,0)(1,0)(2,0)`, estimate `(0,0)(1,0)(2.1,0)`:

```
ATE RMSE 0.0577 m   (the last pose is 0.1 m off)
```

RPE on the same data isolates the second step's 0.1 m error from the accumulated
offset. Reporting only ATE hides whether the drift is uniform or a single jump;
reporting only RPE hides global misalignment.

# 9. Safety and reliability considerations

- A map that is 10 cm wrong may be fine for a vacuum and fatal for a surgical
  robot; define the tolerance from the task.
- Tracking loss must trigger a safe stop, not a guess.
- Dynamic environments invalidate old maps; version them.
- Ground truth itself has uncertainty; report it.

# 10. Assessment and validation

- `python3 -m unittest discover -s tests` passes.
- Given two trajectories, the learner reports ATE/RPE and diagnoses the likely
  failure.
- Results reproduce from the stored trajectories.

# 11. Sources and attribution

- Thrun, Burgard & Fox, *Probabilistic Robotics* — SLAM foundations.
- Campos et al., *ORB-SLAM3* — a modern visual/visual-inertial system.
- `rob.motion-planning` — using the map to plan.

# 12. Competency requirements for progression

- **L1:** explain mapping, localisation, loop closure.
- **L2:** evaluate ATE/RPE and diagnose drift.
- **L3:** design SLAM for a sensor suite.
- **L4:** new algorithms or benchmarks.
