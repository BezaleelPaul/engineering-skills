---
subdomain: civ.structural-analysis
division: '14'
division_title: Civil Engineering
title: Structural Analysis
status: scaffold
prerequisites:
- mech.statics-dynamics
sources:
- name: Structural Analysis (Hibbeler)
  kind: textbook
- name: Matrix Analysis of Framed Structures (Weaver, Gere)
  kind: textbook
---

# Structural Analysis (`civ.structural-analysis`) — scaffold

This subdomain is mapped but has **no executable skill yet**. This file is a
work order, not a capability claim. It is excluded from the agent catalog and
from verified coverage.

## Competencies (from the taxonomy)

- **L1 Basic** — Compute reactions and internal forces in determinate beams, trusses and frames using equilibrium.
- **L2 Intermediate** — Analyse indeterminate structures with force or stiffness methods, and draw shear/moment diagrams correctly.
- **L3 Advanced** — Model three-dimensional structures, account for second-order effects and dynamic loads, and validate against software and hand checks.
- **L4 Expert** — Develop analysis methods or validated models for complex structures beyond standard code cases.

## Prerequisites

- `mech.statics-dynamics`

## Promotion checklist

Replace this scaffold with a real skill, in this order:

1. Create `14-civil-engineering/<skill-name>/`.
2. Write `SKILL.md` with all 12 sections and `metadata.yaml` with
   `taxonomy_refs: [civ.structural-analysis]` and `status: draft`.
3. Ship at least one runnable tool and a test that fails on a plausible mistake.
4. Validate: `python3 00-governance/engineering-skill-standard/tools/validate_skill.py <dir>`.
5. Score: `python3 00-governance/engineering-skill-quality-assurance/tools/score_skill.py <dir>`.
6. Run `python3 scripts/scaffold.py`; this file disappears when the claim lands.

## Sources

- Structural Analysis (Hibbeler) (textbook)
- Matrix Analysis of Framed Structures (Weaver, Gere) (textbook)

## Why the scaffold exists

Coverage is measured two ways: *represented* (mapped by the taxonomy) and
*executable* (backed by a validated skill). This file makes the gap explicit
without pretending it is closed.
