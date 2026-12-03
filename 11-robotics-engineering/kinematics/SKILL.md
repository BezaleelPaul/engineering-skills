---
name: kinematics
description: Compute where a robot arm actually is - frames and transforms, forward and inverse kinematics for a two-link planar arm, workspace limits and singularities, with a runnable calculator. Use when checking a reach, teaching FK/IK, or explaining why a commanded position is impossible.
origin: Engineering-Intelligence/engineering-skills
---

# 1. Definition and objectives

Kinematics maps joint angles to positions and back. This skill makes both
directions concrete and exposes the limits a controller must handle.

Taxonomy subdomain: `rob.kinematics` (prerequisites `mech.statics-dynamics`,
`ai.math-foundations`).

# 2. Prerequisite knowledge

- Vectors, matrices, rotation
- Trigonometry and inverse trig domains
- Degrees of freedom and joints
- Coordinate frames

# 3. Level classification

| Level | Capability |
|---|---|
| 1 Basic | Compute forward kinematics for a 2D arm |
| 2 Intermediate | Solve IK, identify workspace and singularity limits |
| 3 Advanced | 6-DOF, DH parameters, redundancy and calibration |
| 4 Expert | New kinematic formulations or calibration methods |

This skill is written at **level 2**.

# 4. Tools and dependencies

```
tools/arm.py    two-link FK/IK with workspace checks
tests/test_arm.py
```

Planar, ideal joints. Real arms have offsets, joint limits and flexibility; the
procedure says which assumptions to check.

# 5. Engineering methodology

1. **Draw the frames** before the equations.
2. **FK is deterministic**; IK may have zero, one or many solutions.
3. **Check the workspace** before commanding a point.
4. **Singularities** cause unbounded joint rates; avoid or handle them.
5. **Verify with a physical measurement**, not just the model.

# 6. Practical implementation procedures

1. Compute FK for the current angles:

   ```sh
   python3 tools/arm.py fk --l1 1 --l2 1 --t1 30 --t2 60
   # x = 1.366025  y = 1.366025
   ```

2. For a target, solve IK:

   ```sh
   python3 tools/arm.py ik --l1 1 --l2 1 --x 1.2 --y 0.5
   # two solutions: elbow-up and elbow-down
   ```

3. Reject targets outside `|l1−l2| .. l1+l2`.
4. Choose a solution by joint limits and obstacle avoidance, not by convenience.
5. Verify on the hardware with a tape measure or tracking system.

**Acceptance:** FK/IK round-trip within tolerance, workspace checked, solution
choice justified.

**Stop condition:** the target is unreachable or on a singularity — stop; do not
command it and hope the controller clamps. **Rollback:** move to the last known
safe pose.

# 7. Common mistakes and debugging

| Symptom | Cause | Fix |
|---|---|---|
| Position mirrored | angle sign convention | check the frame drawing |
| IK returns NaN | acos out of range | clamp or reject unreachable |
| Jerky motion near limits | singularity | plan around it |
| Two solutions, wrong pick | no selection rule | choose by limits/obstacles |
| Model matches, robot doesn't | link offsets or calibration | measure and calibrate |

# 8. Real-world examples

Equal links of 1 m, angles 30° and 60°:

```
x = 1.366, y = 1.366  (reach 1.93 m of a 2 m maximum)
```

For target (1.2, 0.5) the solver returns two poses; the controller must pick one
based on joint limits. A target at 2.5 m is outside the workspace and must be
rejected before motion starts.

# 9. Safety and reliability considerations

- Unreachable targets and singularities must be rejected by software, not by
  mechanical stops.
- Calibration errors turn a safe clearance into a collision.
- Joint limits are part of kinematics, not an afterthought.
- Verify the model against the physical arm before autonomous motion.

# 10. Assessment and validation

- `python3 -m unittest discover -s tests` passes.
- Given a target, the learner computes solutions, checks reachability and picks one.
- A physical measurement confirms FK within tolerance.

# 11. Sources and attribution

- Craig, *Introduction to Robotics: Mechanics and Control* — frames and IK.
- Lynch & Park, *Modern Robotics* — kinematics and workspace.
- `ai.math-foundations` — the trigonometry and linear algebra.

# 12. Competency requirements for progression

- **L1:** 2D forward kinematics.
- **L2:** IK with workspace and singularity handling.
- **L3:** 6-DOF and calibration.
- **L4:** new formulations or methods.
