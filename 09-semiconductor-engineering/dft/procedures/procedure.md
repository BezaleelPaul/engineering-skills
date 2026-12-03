# Procedure: design a test architecture

1. Pick the fault model and coverage target from the product.
2. Insert scan early; share flops where possible.
3. Choose chains and frequency for the test-time budget.
4. Run ATPG; inspect the undetected faults.
5. Add test points for the unreachable logic.
6. Add memory BIST and boundary scan where needed.
7. Correlate coverage with field escapes.
8. Record the configuration, coverage and escape rate.

**Acceptance:** target coverage, test time within budget, escapes measured.

**Stop:** undetected faults dominate the field failures.

**Rollback:** keep the previous configuration until correlated.
