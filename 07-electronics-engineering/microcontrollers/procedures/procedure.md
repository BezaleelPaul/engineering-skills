# Procedure: peripheral configuration

1. Write the required frequency, resolution and voltage range.
2. Check the timer/ADC clock in the reference manual.
3. Compute prescaler and ARR with `tools/mcu.py pwm`.
4. Confirm the achievable frequency/resolution pair.
5. Configure ADC reference and alignment; compute LSB.
6. Verify on hardware with a scope or known voltage.
7. Record the configuration and the measurement.

**Acceptance:** measured frequency and voltage within tolerance.

**Stop:** frequency/resolution cannot both be met.

**Rollback:** restore the previous configuration until measured.
