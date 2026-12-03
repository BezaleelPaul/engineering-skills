# Procedure: deploy and monitor a model

1. Pin data, preprocessing, code and weights; record metrics.
2. Define the gate: held-out metric, latency budget, fairness check if relevant.
3. Build an immutable artifact and tag it.
4. Shadow the candidate on live traffic; compare predictions and latency.
5. Canary a small share with a pre-registered rollback trigger.
6. Monitor input drift (PSI), prediction distribution, latency and errors.
7. Promote to full when the canary is clean.
8. Retrain on drift or measured degradation, with the same gate.
9. Document the model card and the rollback owner.

**Acceptance:** versioned artifact, gate passed, drift dashboard, tested rollback.

**Stop:** live metrics worse than production at canary.

**Rollback:** redeploy the previous tag.
