# Skill review rubric (100 points)

Deterministic checks are scored by `tools/score_skill.py`. Judgement items are
scored by a reviewer and recorded in `references/reviews/`.

## Weighted dimensions

| Dimension | Points | What earns full marks |
|---|---:|---|
| Structure | 20 | all 12 sections, 7 dirs, name match, no filler |
| Procedure | 20 | 5+ numbered steps, observable results, acceptance + rollback |
| Tests | 20 | executable check, negative case, mutation-sensitive |
| Provenance | 15 | ≥2 licensed sources tied to sections, taxonomy refs |
| Metadata | 10 | level/status/dates correct, versioned |
| Examples | 10 | one complete run, reproducible |
| Benchmark | 5 | protocol present with baseline, or honest `unbenchmarked` |

## Hard gates (any failure blocks release)

1. Structure gate — validator passes.
2. Tests gate — at least one executable test exists.
3. Provenance gate — ≥2 sources with licences.
4. Safety gate — destructive steps declare stop conditions.

## Score bands

| Score | Meaning |
|---:|---|
| 90–100 | reference quality; use as a template |
| 70–89 | release-ready at the declared level |
| 50–69 | draft; usable only with supervision |
| < 50 | not a skill yet; rewrite or merge into another |

## Reviewer notes that must accompany a score

- Environment used for reproduction
- Deviations encountered while following the procedure
- Whether the test fails when the core step is removed
- Level verdict: does the evidence match the claim?
- One specific improvement, even if the skill passes
