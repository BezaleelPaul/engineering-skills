---
subdomain: civ.geotechnical
division: '14'
division_title: Civil Engineering
title: Geotechnical Engineering
status: scaffold
prerequisites:
- civ.structural-analysis
- mech.fluid-mechanics
sources:
- name: Principles of Geotechnical Engineering (Das)
  kind: textbook
- name: Soil Mechanics and Foundations (Budhu)
  kind: textbook
---

# Geotechnical Engineering (`civ.geotechnical`) — scaffold

This subdomain is mapped but has **no executable skill yet**. This file is a
work order, not a capability claim. It is excluded from the agent catalog and
from verified coverage.

## Competencies (from the taxonomy)

- **L1 Basic** — Classify soils, read a borehole log, and compute effective stress and basic bearing capacity.
- **L2 Intermediate** — Design shallow and pile foundations, analyse slope stability and retaining walls, and specify site investigation.
- **L3 Advanced** — Analyse consolidation settlement, liquefaction and soil-structure interaction, and design ground improvement.
- **L4 Expert** — Develop geotechnical methods or validated models for difficult ground conditions.

## Prerequisites

- `civ.structural-analysis`
- `mech.fluid-mechanics`

## Promotion checklist

Replace this scaffold with a real skill, in this order:

1. Create `14-civil-engineering/<skill-name>/`.
2. Write `SKILL.md` with all 12 sections and `metadata.yaml` with
   `taxonomy_refs: [civ.geotechnical]` and `status: draft`.
3. Ship at least one runnable tool and a test that fails on a plausible mistake.
4. Validate: `python3 00-governance/engineering-skill-standard/tools/validate_skill.py <dir>`.
5. Score: `python3 00-governance/engineering-skill-quality-assurance/tools/score_skill.py <dir>`.
6. Run `python3 scripts/scaffold.py`; this file disappears when the claim lands.

## Sources

- Principles of Geotechnical Engineering (Das) (textbook)
- Soil Mechanics and Foundations (Budhu) (textbook)

## Why the scaffold exists

Coverage is measured two ways: *represented* (mapped by the taxonomy) and
*executable* (backed by a validated skill). This file makes the gap explicit
without pretending it is closed.
