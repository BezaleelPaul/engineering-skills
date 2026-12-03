# Benchmark protocol — RTL review

Baseline: engineer reviewing without a checklist or lint gate.

## Tasks

- easy: find a blocking assignment in a clocked block
- medium: find a latch inferred by a combinational case
- hard: a module with three seeded defects across reset, CDC and case coverage

## Metrics

| Metric | Definition |
|---|---|
| defect detection | seeded defects found / total seeded |
| false positives | findings that are not defects |
| time to review | minutes to sign-off |
| regression added | test that would catch the defect again |

## Procedure

1. Seed defects in a known-good module; keep the fix in a private branch.
2. Run baseline and treatment on identical copies.
3. Score findings against the seed list, not against style preferences.

## Status

Unbenchmarked. Needs a small corpus of real modules with known defects.
