# Procedure: op-amp stage check

1. Write the signal requirement (amplitude, frequency, source/load).
2. Choose inverting or non-inverting.
3. Compute gain and choose resistors within noise/bias limits.
4. Compute closed-loop bandwidth (GBW/gain).
5. Compute required slew and compare.
6. Check input common-mode and output swing against the supplies.
7. Bench-check bandwidth and slew with a sine sweep and square wave.

**Acceptance:** gain, bandwidth, slew and swing all satisfy the requirement.

**Stop:** slew-limited or bandwidth-limited at the target signal.

**Rollback:** keep previous stage values until measured.
