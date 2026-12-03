# Fundamentals

## Bring-up order

1. **Power**: current-limited supply, verify each rail, sequencing, ripple.
2. **Clock**: reference clock and PLL lock.
3. **Reset**: release and observe boot pins.
4. **Boot**: ROM, debug port, first console output.
5. **Bus**: enumerate the first device.
6. **Memory**: training and a pattern test.
7. **Firmware**: load and run.

Each stage is a hypothesis; a failure localises to the boundary between stages.

## Fault isolation

Bisect: swap one part, bypass one block, probe one net. Changing two things makes
the result uninformative. Keep a log of what was changed.

## Coverage

Test coverage is the share of the modelled faults detected. Stages combine
independently:

```
coverage = 1 − Π(1 − c_i)
```

Marginal coverage per minute decides whether a stage is worth adding.

## DPPM

Defective parts per million:

```
DPPM = escapes / units × 1e6
```

A useful, comparable number across suppliers and lines.

## Residual defects

```
residual = units × defect rate × (1 − coverage)
```

This links coverage to field escapes and prices the test.

## Manufacturing test

ICT (in-circuit test), flying probe, boundary scan, functional test and burn-in.
Each covers different faults; the plan is the union with its cost.

## Qualification

Temperature, vibration, power cycling and EMC. Qualification is evidence over
units and time, not a single passing board.

## Debug interfaces

JTAG, serial console and trace are part of the design. A board without a debug path
is a board that cannot be brought up twice.
