# Procedure: tune a process loop

1. Perform a step test at the normal operating point.
2. Fit K, tau and dead time; compute the dead-time ratio.
3. Choose a rule: ZN for a quick start, IMC for a defined speed.
4. Compute gains and implement with output limits and anti-windup.
5. Test a setpoint step and a load disturbance.
6. Detune until robust to the expected variation.
7. Check sampling rate and valve behaviour.
8. Record the model, gains and responses.
9. Revisit if the operating point or equipment changes.

**Acceptance:** model fitted, gains computed, responses measured, anti-windup in
place.

**Stop:** dead time dominates and the loop must be fast.

**Rollback:** keep the previous tuning until verified.
