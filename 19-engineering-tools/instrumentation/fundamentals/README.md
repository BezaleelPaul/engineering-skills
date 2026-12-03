# Fundamentals

## The datasheet formula

```
error = ±(a% of reading + b counts)
```

`counts` are least-significant digits at the selected range. The same meter on a
10 V range has 10× the counts error of a 1 V range.

## Resolution

A 10 V range with 0.01 V resolution has 1000 counts. Six digits on a 10 V range
does not mean 1 µV accuracy; the formula decides.

## Range selection

Choose the lowest range above the reading. Auto-ranging can jump during a
transient, changing the error mid-measurement; lock the range when it matters.

## Loading

- Voltmeter: input impedance (10 MΩ typical) divides high-impedance nodes.
- Ammeter: burden voltage shifts the circuit; a shunt changes the current.
- Ohmmeter: two-wire includes lead resistance; four-wire removes it.

## Temperature and time

Add `tempco × ΔT` and the calibration uncertainty. A meter calibrated last year
has a different budget than one calibrated yesterday.

## Pass/fail

Compare tolerance with the expanded uncertainty, not the raw display. When they
are close, use a guard band or report inconclusive.
