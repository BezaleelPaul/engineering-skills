# Procedure: bring up and validate a board

1. Inspect the board; check for shorts and correct assembly.
2. Power with a current limit; verify every rail and the sequence.
3. Clock, reset, boot, bus, memory, firmware — one at a time.
4. Log the first failing stage and the evidence.
5. Isolate by bisection; change one thing per step.
6. Write the test plan with a fault model.
7. Compute cumulative coverage and time per stage.
8. Convert escapes to DPPM; compare with the estimate.
9. Qualify at temperature and with power cycling.
10. Feed field returns back into the fault model.

**Acceptance:** ordered bring-up recorded, coverage computed, escapes measured.

**Stop:** a rail or part is damaged.

**Rollback:** revert to the last known-good configuration.
