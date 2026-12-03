# Procedure: inductor selection

1. Write Vin range, Vout, Iout, frequency and ripple target.
2. Compute duty and required inductance.
3. Compute peak and RMS current.
4. Choose a core and turns; compute B at peak current and hot temperature.
5. Check B against saturation with margin.
6. Compute winding and core loss; check thermal rise.
7. Measure ripple and temperature on the bench.

**Acceptance:** ripple met, B < B_sat with margin, thermal within budget.

**Stop:** saturation at peak current.

**Rollback:** keep the previous magnetics until measured.
