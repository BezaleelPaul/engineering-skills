# Procedure: converter check

1. Compute ideal duty, currents and power.
2. Apply target efficiency and find the loss budget.
3. Estimate conduction and switching loss; reconcile with the budget.
4. Add magnetics and gate-drive losses.
5. Compute junction temperature at worst-case ambient.
6. Review layout: hot loop, grounding, snubber.
7. Measure efficiency at 25/50/100% load and the case temperature.

**Acceptance:** loss budget closes, Tj below limit, efficiency measured at three
loads.

**Stop:** losses exceed measured input power (model or measurement is wrong).

**Rollback:** keep the previous design until measured.
