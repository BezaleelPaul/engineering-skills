---
subdomain: aero.structures
division: '12'
division_title: Aerospace Engineering
title: Aerospace Structures
status: scaffold
prerequisites:
- mech.materials-mechanics
- mech.statics-dynamics
sources:
- name: Aircraft Structures for Engineering Students (Megginson)
  kind: textbook
- name: Bruhn, Analysis and Design of Flight Vehicle Structures
  kind: reference
---

# Aerospace Structures (`aero.structures`) — scaffold

This subdomain is mapped but has **no executable skill yet**. This file is a
work order, not a capability claim. It is excluded from the agent catalog and
from verified coverage.

## Competencies (from the taxonomy)

- **L1 Basic** — Compute stress in thin-walled and beam structures, and explain buckling and fatigue in aircraft structures.
- **L2 Intermediate** — Analyse a wing or fuselage section under load, apply safety factors, and design a lightweight structure.
- **L3 Advanced** — Design for damage tolerance, flutter and aeroelasticity; run certification-style static and fatigue analyses.
- **L4 Expert** — Develop structural concepts or analysis methods with validated weight or life improvements.

## Prerequisites

- `mech.materials-mechanics`
- `mech.statics-dynamics`

## Promotion checklist

Replace this scaffold with a real skill, in this order:

1. Create `12-aerospace-engineering/<skill-name>/`.
2. Write `SKILL.md` with all 12 sections and `metadata.yaml` with
   `taxonomy_refs: [aero.structures]` and `status: draft`.
3. Ship at least one runnable tool and a test that fails on a plausible mistake.
4. Validate: `python3 00-governance/engineering-skill-standard/tools/validate_skill.py <dir>`.
5. Score: `python3 00-governance/engineering-skill-quality-assurance/tools/score_skill.py <dir>`.
6. Run `python3 scripts/scaffold.py`; this file disappears when the claim lands.

## Sources

- Aircraft Structures for Engineering Students (Megginson) (textbook)
- Bruhn, Analysis and Design of Flight Vehicle Structures (reference)

## Why the scaffold exists

Coverage is measured two ways: *represented* (mapped by the taxonomy) and
*executable* (backed by a validated skill). This file makes the gap explicit
without pretending it is closed.
