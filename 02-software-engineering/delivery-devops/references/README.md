# References

- *Accelerate* — the four delivery metrics and what predicts them.
- Google SRE Workbook — release engineering, rollback, error budgets.
- GitHub Actions documentation — triggers, permissions, environments, hardening.
- `se.testing` and `se.version-control` — the evidence the pipeline runs.

## Tool limits

`pipeline_lint.py` checks a workflow's structure and obvious risks by name and
pattern. It cannot know whether the tests are meaningful, whether the deploy is
safe, or whether secrets are exposed at runtime. The pipeline run is the evidence.
