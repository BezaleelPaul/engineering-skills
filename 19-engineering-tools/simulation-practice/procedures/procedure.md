# Procedure: convergence study

1. Pick one scalar of interest (integral, not a single point).
2. Choose three grids with a constant refinement ratio ≥ 1.1.
3. Run the same case; record h and value, coarse to fine.
4. Run `tools/convergence.py fit`.
5. Compare observed order with the scheme's theoretical order.
6. If they disagree, refine further or check boundary conditions; do not report.
7. Report value, GCI, grids and order together.

**Acceptance:** order within ~20% of theory, GCI stated, inputs reproducible.

**Stop:** negative order or growing GCI.

**Rollback:** keep raw runs; never report the fine value alone.
