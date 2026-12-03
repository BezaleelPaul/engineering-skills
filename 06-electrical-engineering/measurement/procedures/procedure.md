# Procedure: measurement with uncertainty

1. Take ≥10 repeated readings; compute the standard error.
2. List instrument accuracy, resolution and any loading/temperature terms.
3. Convert every term to a standard uncertainty.
4. Combine with `tools/uncertainty.py combine`.
5. Expand with k=2 and state it.
6. Compare the tolerance with U; if U is larger, report inconclusive.
7. Record the raw readings and the budget.

**Acceptance:** U reported with k, components listed, verdict defensible.

**Stop:** tolerance < U.

**Rollback:** keep raw data; a budget without raw data is not reproducible.
