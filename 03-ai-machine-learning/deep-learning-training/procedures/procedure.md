# Procedure: train and diagnose

1. Standardise features (the tool does this internally and converts back).
2. Start with a conservative learning rate; confirm the loss drops.
3. Increase the rate until divergence; record that point.
4. Choose a rate an order of magnitude below it.
5. Confirm final loss < initial loss / 100 and finite parameters.
6. Evaluate on held-out data; report train and validation.
7. Record seed/split and hyperparameters with the result.

**Acceptance:** converged, loss reduced by ≥100×, recovered parameters within
tolerance, validation reported.

**Stop:** DIVERGED, NaN, or a flat loss after 10 epochs.

**Rollback:** restore the last converged configuration; keep the divergence case
as a test.
