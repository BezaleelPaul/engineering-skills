---
subdomain: ind.operations-research
division: '16'
division_title: Industrial Engineering
title: Operations Research
status: scaffold
prerequisites:
- res.statistics
- cs.algorithms
sources:
- name: Introduction to Operations Research (Hillier, Lieberman)
  kind: textbook
- name: 'Linear Programming: Foundations and Extensions (Vanderbei)'
  kind: textbook
---

# Operations Research (`ind.operations-research`) — scaffold

This subdomain is mapped but has **no executable skill yet**. This file is a
work order, not a capability claim. It is excluded from the agent catalog and
from verified coverage.

## Competencies (from the taxonomy)

- **L1 Basic** — Formulate a linear program, solve it with a tool, and interpret the objective and constraints.
- **L2 Intermediate** — Model scheduling, routing and inventory problems, and validate a solution against a baseline.
- **L3 Advanced** — Use integer, stochastic or multi-objective optimisation, and analyse sensitivity and bounds.
- **L4 Expert** — Develop new models or algorithms with proven solution-quality or speed improvements.

## Prerequisites

- `res.statistics`
- `cs.algorithms`

## Promotion checklist

Replace this scaffold with a real skill, in this order:

1. Create `16-industrial-engineering/<skill-name>/`.
2. Write `SKILL.md` with all 12 sections and `metadata.yaml` with
   `taxonomy_refs: [ind.operations-research]` and `status: draft`.
3. Ship at least one runnable tool and a test that fails on a plausible mistake.
4. Validate: `python3 00-governance/engineering-skill-standard/tools/validate_skill.py <dir>`.
5. Score: `python3 00-governance/engineering-skill-quality-assurance/tools/score_skill.py <dir>`.
6. Run `python3 scripts/scaffold.py`; this file disappears when the claim lands.

## Sources

- Introduction to Operations Research (Hillier, Lieberman) (textbook)
- Linear Programming: Foundations and Extensions (Vanderbei) (textbook)

## Why the scaffold exists

Coverage is measured two ways: *represented* (mapped by the taxonomy) and
*executable* (backed by a validated skill). This file makes the gap explicit
without pretending it is closed.
