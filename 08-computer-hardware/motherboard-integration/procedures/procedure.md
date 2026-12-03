# Procedure: design a motherboard

1. List rails with voltage and worst-case current.
2. Size the VRM phases and check the per-phase margin at temperature.
3. Plan power sequencing and monitoring.
4. Compute the PDN target impedance from transient droop.
5. Choose the stackup and controlled impedances.
6. Route high-speed buses with continuous reference planes.
7. Check mechanical: connectors, mounting, stiffeners.
8. Measure ripple, droop and temperature on the bench.
9. Record the budget, the stackup and the measurements.

**Acceptance:** budget and phase margin, sequencing, PDN target, measured droop.

**Stop:** transient droop exceeds the part tolerance.

**Rollback:** keep the previous revision until bring-up passes.
