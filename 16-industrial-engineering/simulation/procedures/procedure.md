# Procedure: run a simulation study

1. State the question and the output measure.
2. Build the simplest model that answers it.
3. Validate against a closed-form or historical case.
4. Choose distributions from data, not convenience.
5. Fix seeds; decide warm-up and run length.
6. Run several replications; compute the mean and interval.
7. Compare scenarios with common random numbers.
8. Report the model, assumptions, seeds and interval.
9. Sensitivity-test the dominant input.

**Acceptance:** validated model, seeds recorded, interval reported, assumptions
stated.

**Stop:** the model cannot reproduce a known case.

**Rollback:** keep the previous model and results until the new one validates.
