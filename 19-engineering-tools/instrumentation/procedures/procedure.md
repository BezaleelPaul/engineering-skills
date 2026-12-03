# Procedure: instrument error budget

1. Record reading, range, resolution and accuracy spec.
2. Compute: `tools/instrument_spec.py error`.
3. Add temperature and calibration terms if significant.
4. Compare expanded uncertainty with the tolerance.
5. If close, use a guard band or report inconclusive.
6. Record instrument, range, resolution and calibration date.
7. For low resistance or high impedance, choose 4-wire or buffer respectively.

**Acceptance:** budget at the real range, verdict defensible.

**Stop:** tolerance below computed error; change instrument or method.

**Rollback:** keep the calculation with the measurement record.
