# References

- Fowler, *Refactoring* — the catalogue of behaviour-preserving moves used here.
- Ousterhout, *A Philosophy of Software Design* — complexity as dependencies and
  obscurity; deep modules.
- McCabe (1976) — cyclomatic complexity, the metric implemented in the tool.
- `se.architecture` — the boundary-level view; this skill works inside a module.

## Thresholds

Budgets are local policy. The defaults (10 complexity, 60 lines) are starting
points for review, not universal standards. Publish deviations in the repository
so reviewers can tell policy from accidents.
