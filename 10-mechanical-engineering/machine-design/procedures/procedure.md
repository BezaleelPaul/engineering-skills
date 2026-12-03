# Procedure: size a bearing

1. Build the duty cycle: load, speed, duration, shock.
2. Compute the equivalent load `P` for radial and axial components.
3. Set the target life in hours from the application.
4. Compute the required rating with `tools/bearing.py required`.
5. Select a bearing with `C` at or above the requirement, inside the envelope.
6. Check the static rating and the fit.
7. Check shaft stress and deflection at the bearing seats.
8. Record the duty, `P`, life target and selected part.
9. Verify on a run-in: temperature, noise, vibration.

**Acceptance:** life and static check pass, fits correct, shaft verified.

**Stop:** required rating does not fit the envelope.

**Rollback:** keep the previous part until the new one is verified.
