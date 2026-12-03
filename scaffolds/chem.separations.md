---
subdomain: chem.separations
division: '13'
division_title: Chemical Engineering
title: Separation Processes
status: scaffold
prerequisites:
- chem.thermodynamics
- chem.transport-phenomena
sources:
- name: Separation Process Principles (Seader, Henley, Roper)
  kind: textbook
- name: "Perry's Chemical Engineers' Handbook \u2014 distillation"
  kind: reference
---

# Separation Processes (`chem.separations`) — scaffold

This subdomain is mapped but has **no executable skill yet**. This file is a
work order, not a capability claim. It is excluded from the agent catalog and
from verified coverage.

## Competencies (from the taxonomy)

- **L1 Basic** — Explain distillation, absorption, extraction and drying, and compute a simple stage or theoretical plate count.
- **L2 Intermediate** — Design a distillation column with McCabe-Thiele or rigorous simulation, and select a separation route for a mixture.
- **L3 Advanced** — Optimise a separation train for energy and cost, handle azeotropes, and design membrane or adsorption processes.
- **L4 Expert** — Develop separation schemes or intensification methods with measured energy or purity gains.

## Prerequisites

- `chem.thermodynamics`
- `chem.transport-phenomena`

## Promotion checklist

Replace this scaffold with a real skill, in this order:

1. Create `13-chemical-engineering/<skill-name>/`.
2. Write `SKILL.md` with all 12 sections and `metadata.yaml` with
   `taxonomy_refs: [chem.separations]` and `status: draft`.
3. Ship at least one runnable tool and a test that fails on a plausible mistake.
4. Validate: `python3 00-governance/engineering-skill-standard/tools/validate_skill.py <dir>`.
5. Score: `python3 00-governance/engineering-skill-quality-assurance/tools/score_skill.py <dir>`.
6. Run `python3 scripts/scaffold.py`; this file disappears when the claim lands.

## Sources

- Separation Process Principles (Seader, Henley, Roper) (textbook)
- Perry's Chemical Engineers' Handbook — distillation (reference)

## Why the scaffold exists

Coverage is measured two ways: *represented* (mapped by the taxonomy) and
*executable* (backed by a validated skill). This file makes the gap explicit
without pretending it is closed.
