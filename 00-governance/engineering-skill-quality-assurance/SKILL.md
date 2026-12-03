---
name: engineering-skill-quality-assurance
description: Review and scoring gates for ESR engineering skills - evidence levels, a weighted rubric, independence requirements, failure-mode checks and the benchmark protocol that decides whether a skill actually improves agent output. Use before marking any skill active, when auditing an existing skill set, or when designing an evaluation harness.
origin: Engineering-Intelligence/engineering-skills
---

# 1. Definition and objectives

Quality assurance answers one question: **would this skill make a competent
engineer (or agent) succeed where they would otherwise fail?** Everything else
is presentation. This skill defines the gates a skill must pass, the rubric used
to score it, and the benchmark that proves value.

# 2. Prerequisite knowledge

- `engineering-skill-standard` (structure and levels)
- `res.experiment-design` (controls, baselines, replication)
- Basic statistics: effect size, confidence interval, multiple comparisons

# 3. Level classification

| Level | QA capability |
|---|---|
| 1 Basic | Applies the checklist to a single skill and records defects |
| 2 Intermediate | Scores with the rubric, runs the acceptance test, and blocks a bad skill |
| 3 Advanced | Designs the benchmark, controls for task difficulty, and reports effect size |
| 4 Expert | Changes the rubric or benchmark in a way that measurably improves the skill set |

# 4. Tools and dependencies

```
tools/score_skill.py        rubric scorer (deterministic checks + manual scores)
references/rubric.md        weighted rubric and gate definitions
references/evidence.md      what counts as evidence per level
benchmarks/protocol.md      how to measure skill impact
tests/test_rubric.py        proves the scorer rejects a bad skill
```

No network access is required. The scorer reads a skill directory and prints a
score plus pass/fail per gate.

# 5. Engineering methodology

**Gate order matters.** Cheap, objective gates run first; judgement gates last.

1. **Structural gate** — validator passes, sections present, metadata complete.
2. **Evidence gate** — claimed level is supported by the declared evidence.
3. **Executability gate** — the procedure can be followed with the stated tools,
   and its acceptance check is observable.
4. **Independence gate** — a second person/agent, given only the skill, reaches
   the same result.
5. **Safety gate** — destructive steps have stop conditions and rollback.
6. **Value gate** — benchmark shows improvement over a no-skill baseline, or the
   skill is explicitly marked `unbenchmarked`.

A skill that passes 1–5 but not 6 may be `active` only with
`evidence: unbenchmarked` in metadata.

# 6. Practical implementation procedures

1. Run the structural and rubric checks:

   ```sh
   python3 00-governance/engineering-skill-quality-assurance/tools/score_skill.py <skill-dir>
   ```

2. Read the skill as if you had never seen the domain. Mark every sentence that
   assumes knowledge not listed in section 2.
3. Execute the procedure in a clean environment. Record every deviation.
4. Run the acceptance test, then deliberately break one input and confirm the
   test fails.
5. For level ≥3, reproduce the measurement independently. If you cannot, the
   level drops.
6. Record the review in `references/reviews/<name>-<date>.md`: scorer output,
   deviations, verdict, reviewer.

# 7. Common mistakes and debugging

| Failure | Why it happens | Detection |
|---|---|---|
| Everything scores 5/5 | rubric used as a formality | compare a deliberately bad skill; the scorer must reject it |
| Skill "works" only for the author | unstated environment or credentials | independence gate, clean machine |
| Benchmark wins because the task was easy | no difficulty stratification | include easy/medium/hard tasks and report per stratum |
| Benchmark wins from longer context | skill adds tokens, not capability | report cost per success, not success alone |
| Test asserts the implementation, not the requirement | test written from code | write the check from the procedure's stated outcome |
| Level 4 claimed from a single run | no replication | require independent review + repeat |

# 8. Real-world examples

- A PCB skill that says "route the high-speed nets" fails executability; a
  version that names stackup, impedance, length-matching tolerance and a
  TDR measurement passes.
- A debugging skill that says "use logs" fails the value gate; a version that
  prescribes bisect + trace + a reproduction command improves median time to
  cause in a measured trial.
- `00-governance/engineering-skill-standard/tools/validate_skill.py` failing on a missing
  section is the structural gate doing its job.

# 9. Safety and reliability considerations

- Never run an unreviewed procedure on production hardware or data.
- Benchmark tasks must be sandboxed; a skill that "passes" by destructive action
  is a failure, not a result.
- Keep review records; a green CI badge is not a review.
- Deprecate rather than delete: consumers may depend on the old skill.

# 10. Assessment and validation

A skill is **release-ready** when:

- validator exits 0 and the scorer reports no gate below threshold;
- the acceptance test fails when the core step is removed (mutation check);
- an independent reviewer reproduces the example;
- the review record exists and names the reviewer and date;
- for level ≥3, a benchmark table with baseline, treatment, n and effect size.

# 11. Sources and attribution

- ESR Master Engineering Taxonomy v1 (`res.experiment-design`,
  `res.statistics`, `res.reproducibility`).
- Diátaxis — separating reference from how-to prevents unverifiable prose.
- ACM Artifact Review and Badging — the independence and reproducibility
  vocabulary used here.
- Google SRE postmortem culture — blameless, evidence-first review.

# 12. Competency requirements for progression

- **L1:** apply the checklist and file defects.
- **L2:** score, run the acceptance test, and block a defective skill.
- **L3:** design and run a controlled benchmark, report effect size and cost.
- **L4:** change the rubric/benchmark and show improvement across a skill set.
