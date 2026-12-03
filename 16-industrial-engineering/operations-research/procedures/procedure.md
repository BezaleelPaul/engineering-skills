# Procedure: model an allocation problem

1. Name the decisions and their units.
2. Write the objective in the units that matter.
3. Write every constraint, including the ones that seem obvious.
4. Check the data satisfies the constraints before solving.
5. Solve a small instance; compare with greedy and with hand calculation.
6. Inspect the dual/sensitivity if available.
7. Validate the answer with the operation owner.
8. Scale only after the small model is trusted.
9. Record model, data version and decision.

**Acceptance:** formulation, small solved case, validation and sensitivity.

**Stop:** the assumptions do not match the operation.

**Rollback:** keep the previous plan and model.
