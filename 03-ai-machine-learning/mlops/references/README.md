# References

- Sculley et al., *Hidden Technical Debt in ML Systems* — operational risk.
- Google, *ML Test Score* — production readiness.
- Siddiqi, *Credit Risk Scorecards* — PSI formulation and bands.
- `se.delivery-devops` — CI/CD, secrets and rollback mechanics.
- `ai.classical-ml` — the metrics being gated.

## Tool limits

`drift.py` computes PSI for a single binned variable. It does not detect concept
drift (which needs labels), does not test multiple variables jointly, and does not
choose the bins. A PSI in the stable band is not proof that the model is fine; it
is one cheap signal among several.
