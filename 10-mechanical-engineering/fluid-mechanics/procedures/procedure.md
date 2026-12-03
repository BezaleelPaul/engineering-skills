# Procedure: size a line and a pump

1. Fix flow rate and fluid properties.
2. Choose a diameter; compute velocity and Reynolds number.
3. Compute the friction factor for the regime.
4. Sum major losses over the developed length.
5. Add minor losses for every fitting and valve.
6. Build the system curve: `Δp` at several flows.
7. Match the pump curve at the duty point.
8. Check NPSH with the hottest expected fluid.
9. Measure flow and pressure on the built system.

**Acceptance:** regime and `f` computed, all losses summed, duty point and NPSH
checked.

**Stop:** NPSHa below NPSHr.

**Rollback:** keep the previous line size until measured.
