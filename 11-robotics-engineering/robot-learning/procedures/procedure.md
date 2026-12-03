# Procedure: evaluate a policy

1. Define success and partial success before the first trial.
2. Fix the evaluation set: objects, poses, lighting, start states.
3. Choose the trial count for the effect size you care about.
4. Randomise trial order and placement.
5. Run, recording failures and their modes.
6. Report the rate with a Wilson interval.
7. Compare checkpoints on the same set, using the difference interval.
8. Test held-out objects and positions.
9. Record simulator, seeds and evaluation set with the number.

**Acceptance:** defined success, ≥30 trials, interval, held-out transfer.

**Stop:** success only in the training configuration.

**Rollback:** keep the previous checkpoint and logs.
