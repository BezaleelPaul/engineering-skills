# Procedure: boundary review

1. Run `tools/deps.py report <src> --fail-on-cycle --max-fan-out <N>`.
2. List every cycle; for each, identify the smallest extractable module that
   would break it.
3. Sort modules by fan-in; flag any module whose change affects more than the
   agreed number of callers.
4. Check the intended layering rule against the actual edges.
5. Write an ADR: context, options, chosen seam, migration cost, rollback.
6. Add contract tests at the boundary before moving code.
7. Apply one seam per change; re-run the report.

**Acceptance:** no unintended cycles, fan-out within budget, ADR merged.

**Stop:** cycle crosses a deployable boundary or a database ownership line.

**Rollback:** keep re-export shims; revert the seam, not the tests.
