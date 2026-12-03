# Procedure: close timing

1. Draw the clock domains and resets.
2. Write the RTL with a single clock per module where possible.
3. Compute the setup and hold budget for the target period.
4. Pipeline the longest combinational paths if setup fails.
5. Fix skew or short paths if hold fails.
6. Add synchronisers or FIFOs at every CDC.
7. Write a self-checking testbench; simulate before synthesis.
8. Write constraints: clocks, I/O delays, false paths.
9. Run static timing analysis; confirm no unconstrained paths.
10. Test on hardware at the target and at temperature/voltage extremes.

**Acceptance:** setup and hold met, CDC handled, testbench self-checking.

**Stop:** the pipelining needed breaks the latency budget.

**Rollback:** keep the last bitstream that passed on hardware.
