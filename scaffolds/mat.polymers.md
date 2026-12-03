---
subdomain: mat.polymers
division: '15'
division_title: Materials Engineering
title: Polymers and Composites
status: scaffold
prerequisites:
- mat.phase-thermodynamics
sources:
- name: Polymer Science and Technology (Fried)
  kind: textbook
- name: Mechanics of Composite Materials (Jones)
  kind: textbook
---

# Polymers and Composites (`mat.polymers`) — scaffold

This subdomain is mapped but has **no executable skill yet**. This file is a
work order, not a capability claim. It is excluded from the agent catalog and
from verified coverage.

## Competencies (from the taxonomy)

- **L1 Basic** — Distinguish thermoplastics, thermosets and elastomers, and explain molecular weight, Tg and crystallinity.
- **L2 Intermediate** — Select a polymer or composite for a application, and relate processing to anisotropy and properties.
- **L3 Advanced** — Design for viscoelasticity, ageing and fibre-matrix failure; model composite strength and durability.
- **L4 Expert** — Develop polymer/composite systems or recycling methods with validated performance.

## Prerequisites

- `mat.phase-thermodynamics`

## Promotion checklist

Replace this scaffold with a real skill, in this order:

1. Create `15-materials-engineering/<skill-name>/`.
2. Write `SKILL.md` with all 12 sections and `metadata.yaml` with
   `taxonomy_refs: [mat.polymers]` and `status: draft`.
3. Ship at least one runnable tool and a test that fails on a plausible mistake.
4. Validate: `python3 00-governance/engineering-skill-standard/tools/validate_skill.py <dir>`.
5. Score: `python3 00-governance/engineering-skill-quality-assurance/tools/score_skill.py <dir>`.
6. Run `python3 scripts/scaffold.py`; this file disappears when the claim lands.

## Sources

- Polymer Science and Technology (Fried) (textbook)
- Mechanics of Composite Materials (Jones) (textbook)

## Why the scaffold exists

Coverage is measured two ways: *represented* (mapped by the taxonomy) and
*executable* (backed by a validated skill). This file makes the gap explicit
without pretending it is closed.
