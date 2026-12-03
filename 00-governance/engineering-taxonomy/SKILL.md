---
name: engineering-taxonomy
description: Navigate the ESR Master Engineering Taxonomy v1 - 19 divisions, 146 subdomains and 584 graded competencies with prerequisites and sources. Use to choose what to learn or build next, resolve prerequisite order, map a task to the right discipline, or scaffold a new skill from a subdomain.
origin: Engineering-Intelligence/engineering-skills
---

# 1. Definition and objectives

The taxonomy is the map of engineering capability this repository is built on.
This skill is how an agent uses it: find the right subdomain, respect
prerequisites, read the four-level ladder, and generate a skill stub that cites
the subdomain.

Objectives: no random skill generation; every skill traces to a subdomain; no
topic is claimed at a level it cannot evidence.

# 2. Prerequisite knowledge

- `engineering-skill-standard`
- JSON or CSV reading (`taxonomy/engineering-taxonomy.json`,
  `taxonomy/inventory.csv`)
- Python 3.10+ for the query tool

# 3. Level classification

| Level | Capability |
|---|---|
| 1 Basic | Find a subdomain and read its four competencies and sources |
| 2 Intermediate | Plan a prerequisite-ordered path and scaffold a compliant skill |
| 3 Advanced | Identify gaps, propose new subdomains, and maintain cross-division edges |
| 4 Expert | Extend the taxonomy with validated competencies adopted across disciplines |

# 4. Tools and dependencies

```
taxonomy/engineering-taxonomy.yaml       source of truth (19 division files)
taxonomy/engineering-taxonomy.json       generated, for agents
taxonomy/inventory.csv                   flattened rows: subdomain × level
scripts/generate.py                      validate + regenerate
tools/taxonomy_query.py                  CLI: search, show, path, next, stub
```

# 5. Engineering methodology

1. **Start from the task noun.** "Design a buck converter" → `ee.power-electronics`
   not `el.pcb-design`. The later skill is needed to build it, not to design it.
2. **Read all four levels** and pick the lowest one that covers the task.
3. **Resolve prerequisites** transitively before starting; a missing prerequisite
   is the usual cause of a failed attempt, not lack of talent.
4. **Cite the subdomain id** in the skill's `metadata.yaml: taxonomy_refs`.
5. **Never invent a subdomain inline.** Add it to the YAML, validate, regenerate.

# 6. Practical implementation procedures

```sh
# search across ids, titles and competencies
python3 00-governance/engineering-taxonomy/tools/taxonomy_query.py search "power electronics"

# show one subdomain: levels, prerequisites, sources
python3 00-governance/engineering-taxonomy/tools/taxonomy_query.py show ee.power-electronics

# full prerequisite path, in order
python3 00-governance/engineering-taxonomy/tools/taxonomy_query.py path se.testing

# what to learn after a subdomain (direct dependants)
python3 00-governance/engineering-taxonomy/tools/taxonomy_query.py next ee.circuit-fundamentals

# scaffold a skill directory from a subdomain
python3 scripts/new_skill.py --subdomain ee.power-electronics --name buck-converter-design

# validate + regenerate after editing a division file
python3 scripts/generate.py --check && python3 scripts/generate.py
```

Workflow for a new initiative:

1. Map the initiative to 1–3 subdomains.
2. Print the prerequisite path for each.
3. Mark which levels are already evidenced in this repository (search `skills/`).
4. Author only the missing level-1/2 skills first.
5. Level 3/4 skills require an artifact and a benchmark before creation.

# 7. Common mistakes and debugging

| Symptom | Cause | Fix |
|---|---|---|
| "No skill for this task" | searched only titles | `search` also scans competency text; widen the query |
| Skill duplicates an existing one | skipped `search` | check `taxonomy_refs` and skill names first |
| Prerequisite chain looks wrong | cross-division edge missing | add the edge to YAML, then validate |
| Generated docs and JSON disagree | edited `docs/` by hand | edit `taxonomy/divisions/*.yaml` and regenerate |
| Level 4 claimed with no artifact | taxonomy read as a syllabus | level 4 requires a novel, reviewed result |
| Cycle in prerequisites | two subdomains depend on each other | break the weaker edge; the validator rejects cycles |

# 8. Real-world examples

- **Build a classroom broadcast system** → `sys.networking`,
  `el.embedded-c`, `se.architecture`. The prerequisite path starts at
  `sys.linux-administration`, which is why networking debugging precedes media
  work.
- **Understand a GPU** → `hw.gpu-architecture`, whose prerequisites include
  `hw.computer-architecture` and `cs.concurrency`; `semi.rtl-design` is needed
  only if you intend to implement it.
- **Ship a clinical ML model** → `ai.deep-learning`, `ai.mlops`,
  `se.application-security`, with `res.statistics` for the evaluation claim.

# 9. Safety and reliability considerations

- Do not present a subdomain as mastered because a skill exists; check the
  evidence level.
- Level definitions are load-bearing: a wrong level misleads planning and hiring.
- High-risk subdomains (`ee.electrical-safety`, `chem.process-safety`,
  `rob.safety-standards`, `aero.certification`) must never be downgraded to
  "read this" — they require supervised practice.
- Regenerate rather than hand-edit generated files; CI rejects drift.

# 10. Assessment and validation

- `scripts/generate.py --check` passes (unique ids, all prereqs exist, no
  cycles, four levels per subdomain, sources present).
- A query returns the expected subdomain for a real task.
- A scaffolded skill passes `validate_skill.py` and cites the subdomain.
- `taxonomy/inventory.csv` has exactly `subdomains × 4` competency rows.

# 11. Sources and attribution

- ESR Master Engineering Taxonomy v1 — generated from
  `taxonomy/divisions/*.yaml`.
- ACM/IEEE Computing Curricula and INCOSE SE Handbook — level structuring.
- Bloom's taxonomy — the progression from recall to synthesis used for L1→L4.

# 12. Competency requirements for progression

- **L1:** locate a subdomain and explain its four levels.
- **L2:** produce a prerequisite-ordered plan with a validated skill stub.
- **L3:** audit a division for gaps and add missing cross-division edges.
- **L4:** extend the taxonomy with competencies that survive peer review.
