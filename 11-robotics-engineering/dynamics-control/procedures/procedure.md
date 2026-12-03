# Procedure: tune a loop

1. Identify `K` and `τ` from a step test.
2. Simulate P-only; record offset.
3. Add I; verify offset removed without excessive overshoot.
4. Add D only if needed; filter noise.
5. Apply actuator limit; add anti-windup.
6. Start hardware tuning below simulated gains.
7. Record step response, gains and load.

**Acceptance:** metrics meet the requirement and hardware matches simulation.

**Stop:** oscillation or saturation at required gains.

**Rollback:** revert to the last stable gains.
