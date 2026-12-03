# Procedure: pose calculation

1. Draw frames and link lengths.
2. Compute FK and verify against a known pose.
3. For a target, compute IK.
4. Reject if outside the workspace.
5. Choose a solution by limits/obstacles.
6. Avoid singular configurations.
7. Verify on hardware.

**Acceptance:** FK/IK consistent, target reachable, solution justified.

**Stop:** unreachable or singular target.

**Rollback:** return to the last safe pose.
