---
name: engineering-skill-standard
description: The normative authoring standard for ESR engineering skills - required 12 sections, directory layout, metadata schema, four-level competency scale, naming and the machine validator. Use when creating, reviewing or migrating any engineering skill so it is executable, testable and attributable rather than a tutorial.
origin: Engineering-Intelligence/engineering-skills
---

# 1. Definition and objectives

A **skill** is a self-contained, executable unit of engineering capability. It is
not an article and not a prompt: it must let an agent (or engineer) *do* the
work, *check* the result, and *know when the check is insufficient*.

This skill defines Standard v1 and ships the validator that enforces it.

Objectives:

- One structure for every discipline, so skills compose.
- Claims tied to evidence, so levels mean something.
- A validator that fails closed, so drift is caught in CI.

# 2. Prerequisite knowledge

- Markdown and YAML front matter
- Python 3.10+ (to run `tools/validate_skill.py`)
- The division taxonomy in `taxonomy/engineering-taxonomy.json`
- Git basics (`tool.git`)

# 3. Level classification

| Level | Name | Definition | Required evidence |
|---|---|---|---|
| 1 | Basic | Understands terminology and principles; can implement a known solution | worked example + assessment questions |
| 2 | Intermediate | Builds a working system to an external standard | repeatable procedure + acceptance test |
| 3 | Advanced | Optimises under real constraints and justifies trade-offs | measured before/after + decision record |
| 4 | Expert | Creates a method, architecture or result that did not exist | novel artifact, independent review, replication |

A skill declares exactly one level in `metadata.yaml`. A level-4 claim without
independent review is invalid and must be marked `status: draft`.

# 4. Tools and dependencies

```
skills/<name>/
├── SKILL.md            # required, frontmatter: name, description
├── metadata.yaml       # required, schema below
├── fundamentals/       # theory, definitions, constraints
├── procedures/         # step-by-step, executable instructions
├── examples/           # runnable or verifiable worked examples
├── tools/              # scripts the agent can run
├── references/         # standards, papers, provenance
├── tests/              # checks that fail when the skill is wrong
├── benchmarks/         # measure whether the skill improves outcomes
└── 20-...              # no other top-level dirs
```

`metadata.yaml`:

```yaml
name: engineering-skill-standard
version: 1.0.0
level: 2
division: 00-governance
status: active          # draft | active | deprecated
license: CC-BY-4.0
taxonomy_refs: [res.reproducibility]
sources:
  - name: ESR Master Engineering Taxonomy v1
    kind: standard
validated_by: tools/validate_skill.py
last_reviewed: 2026-12-03
```

Naming: lowercase kebab-case, no level suffix, no tool names as the whole name.
The `description` frontmatter must state capability *and* activation trigger.

# 5. Engineering methodology

1. **Select the subdomain** from the taxonomy; record its id in `taxonomy_refs`.
2. **Write the level honestly.** Choose the lowest level the artifact proves.
3. **Procedure first.** If you cannot write numbered steps, the skill is not yet
   executable — don't write prose to compensate.
4. **Define the check before the content.** What command, measurement or review
   proves the procedure worked?
5. **Collect sources** while researching; never retrofit citations.
6. **Validate** with `tools/validate_skill.py` and run the tests.
7. **Benchmark** against a no-skill baseline before claiming it helps.

# 6. Practical implementation procedures

```sh
# scaffold a new skill from a subdomain
python3 scripts/new_skill.py --subdomain se.testing --name failure-reproduction

# validate one skill
python3 00-governance/engineering-skill-standard/tools/validate_skill.py <path-to-skill>

# validate the whole repository (CI runs this)
python3 scripts/validate_repo.py
```

Authoring order that minimizes rework:

1. `SKILL.md` sections 1, 3, 5 (definition, level, method).
2. `procedures/` numbered steps.
3. `tests/` the check.
4. `examples/` one small, complete run.
5. `references/` sources and the standards invoked.
6. `benchmarks/` protocol and, later, results.

# 7. Common mistakes and debugging

| Symptom | Cause | Fix |
|---|---|---|
| Validator rejects frontmatter | `name` ≠ directory, or missing `description` | `name` must equal the folder name exactly |
| Skill reads like a blog post | no numbered procedure | move all "how" into `procedures/` |
| Level inflation | level 3/4 without measurement | downgrade or add the measurement |
| Unusable by another agent | absolute paths, missing deps | document tools, provide a one-command example |
| Broken after a year | no `last_reviewed` / no CI | validate in CI on every push |
| Sources look decorative | citation not used by any step | tie each source to the section it supports |

# 8. Real-world examples

- `00-governance/engineering-attribution/` — a level-2 skill whose check is a
  provenance audit of another skill.
- `00-governance/engineering-taxonomy/` — level-2, with a runnable query tool.
- `00-governance/engineering-skill-quality-assurance/` — level-3, because it includes a
  scored rubric and a benchmark protocol with measured outcomes.

# 9. Safety and reliability considerations

- Never execute a procedure that can damage hardware, data or people without a
  stated stop condition and rollback.
- Skills that touch live systems must declare blast radius and required
  permissions in `procedures/`.
- Do not paste secrets into `examples/`; use placeholders and fail loudly if a
  real key pattern is detected.
- A skill that cannot be validated must set `status: draft`, not pretend.

# 10. Assessment and validation

A skill passes Standard v1 when:

1. `tools/validate_skill.py` exits 0.
2. Required sections 1–12 are present and non-empty.
3. Every procedure step has an observable result.
4. `tests/` contains at least one check that would fail on a plausible mistake.
5. `metadata.yaml` declares level, license, taxonomy refs and sources.
6. `last_reviewed` is within 12 months for `status: active`.

# 11. Sources and attribution

- ESR Master Engineering Taxonomy v1 (`taxonomy/engineering-taxonomy.yaml`).
- Diátaxis documentation framework — the split between tutorial, how-to,
  reference and explanation (this standard keeps only how-to + reference +
  check).
- ISO/IEC/IEEE 24765 — systems and software engineering vocabulary, for the
  level definitions.
- Skill format conventions shared by the Antigravity/OpenCode catalog
  (frontmatter `name` + `description`).

# 12. Competency requirements for progression

- **To use this skill (L1):** produce a valid skill skeleton that passes the
  validator.
- **To reach L2:** author a skill whose procedure another engineer can follow
  without asking you a question.
- **To reach L3:** maintain a division's skill set, including review, deprecation
  and benchmark evidence.
- **To reach L4:** contribute a change to this standard that measurably improves
  skill quality or agent success, with before/after data.
