---
subdomain: mat.crystal-structure
division: '15'
division_title: Materials Engineering
title: Structure and Bonding
status: scaffold
prerequisites:
- xd.applied-physics
sources:
- name: 'Materials Science and Engineering: An Introduction (Callister, Rethwisch)'
  kind: textbook
- name: Introduction to Materials Science for Engineers (Shackelford)
  kind: textbook
---

# Structure and Bonding (`mat.crystal-structure`) — scaffold

This subdomain is mapped but has **no executable skill yet**. This file is a
work order, not a capability claim. It is excluded from the agent catalog and
from verified coverage.

## Competencies (from the taxonomy)

- **L1 Basic** — Describe atomic bonding, crystal lattices, Miller indices and the difference between crystalline and amorphous materials.
- **L2 Intermediate** — Relate crystal structure and defects (vacancies, dislocations, grain boundaries) to observed properties.
- **L3 Advanced** — Analyse texture, defects and interfaces, and predict how processing changes structure and behaviour.
- **L4 Expert** — Establish new structure-property relationships with experimental evidence.

## Prerequisites

- `xd.applied-physics`

## Promotion checklist

Replace this scaffold with a real skill, in this order:

1. Create `15-materials-engineering/<skill-name>/`.
2. Write `SKILL.md` with all 12 sections and `metadata.yaml` with
   `taxonomy_refs: [mat.crystal-structure]` and `status: draft`.
3. Ship at least one runnable tool and a test that fails on a plausible mistake.
4. Validate: `python3 00-governance/engineering-skill-standard/tools/validate_skill.py <dir>`.
5. Score: `python3 00-governance/engineering-skill-quality-assurance/tools/score_skill.py <dir>`.
6. Run `python3 scripts/scaffold.py`; this file disappears when the claim lands.

## Sources

- Materials Science and Engineering: An Introduction (Callister, Rethwisch) (textbook)
- Introduction to Materials Science for Engineers (Shackelford) (textbook)

## Why the scaffold exists

Coverage is measured two ways: *represented* (mapped by the taxonomy) and
*executable* (backed by a validated skill). This file makes the gap explicit
without pretending it is closed.
