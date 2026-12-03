# Procedure: complexity-driven refactor

1. Run `tools/complexity.py scan <package> --max 10 --max-lines 60`.
2. Classify each finding: essential or accidental.
3. Choose one accidental case with tests around it.
4. Strengthen the tests if the behaviour is not pinned.
5. Refactor in one behaviour-preserving step (extract, table, polymorphic call).
6. Run tests and the gate again; record before/after.
7. Review the diff for stray changes; keep the commit focused.

**Acceptance:** function under budget, tests unchanged and green, numbers in the
PR description.

**Stop:** the refactor requires a behaviour change — split into a separate PR.

**Rollback:** revert the single commit; tests and gate return to baseline.

**Frequency:** run the gate in CI on changed files, not the whole repo, to keep
the signal actionable.
