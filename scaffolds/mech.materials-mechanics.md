---
subdomain: mech.materials-mechanics
division: '10'
division_title: Mechanical Engineering
title: Mechanics of Materials
status: scaffold
prerequisites:
- mech.statics-dynamics
- mat.mechanical-behavior
sources:
- name: Mechanics of Materials (Hibbeler)
  kind: textbook
- name: Shigley's Mechanical Engineering Design
  kind: textbook
---

# Mechanics of Materials (`mech.materials-mechanics`) — scaffold

This subdomain is mapped but has **no executable skill yet**. This file is a
work order, not a capability claim. It is excluded from the agent catalog and
from verified coverage.

## Competencies (from the taxonomy)

- **L1 Basic** — Compute stress, strain and elastic deformation under axial, bending and torsional loads, and read a stress-strain curve.
- **L2 Intermediate** — Apply failure theories, analyse combined loading, and select a material and safety factor for a real part.
- **L3 Advanced** — Analyse fatigue, creep, buckling and fracture; design for a target life with quantified uncertainty.
- **L4 Expert** — Develop constitutive models or validated design methods for new materials or extreme conditions.

## Prerequisites

- `mech.statics-dynamics`
- `mat.mechanical-behavior`

## Promotion checklist

Replace this scaffold with a real skill, in this order:

1. Create `10-mechanical-engineering/<skill-name>/`.
2. Write `SKILL.md` with all 12 sections and `metadata.yaml` with
   `taxonomy_refs: [mech.materials-mechanics]` and `status: draft`.
3. Ship at least one runnable tool and a test that fails on a plausible mistake.
4. Validate: `python3 00-governance/engineering-skill-standard/tools/validate_skill.py <dir>`.
5. Score: `python3 00-governance/engineering-skill-quality-assurance/tools/score_skill.py <dir>`.
6. Run `python3 scripts/scaffold.py`; this file disappears when the claim lands.

## Sources

- Mechanics of Materials (Hibbeler) (textbook)
- Shigley's Mechanical Engineering Design (textbook)

## Why the scaffold exists

Coverage is measured two ways: *represented* (mapped by the taxonomy) and
*executable* (backed by a validated skill). This file makes the gap explicit
without pretending it is closed.
