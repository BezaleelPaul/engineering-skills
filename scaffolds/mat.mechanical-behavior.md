---
subdomain: mat.mechanical-behavior
division: '15'
division_title: Materials Engineering
title: Mechanical Behaviour
status: scaffold
prerequisites:
- mat.phase-thermodynamics
sources:
- name: Mechanical Behavior of Materials (Courtney)
  kind: textbook
- name: Deformation and Fracture Mechanics of Engineering Materials (Hertzberg)
  kind: textbook
---

# Mechanical Behaviour (`mat.mechanical-behavior`) — scaffold

This subdomain is mapped but has **no executable skill yet**. This file is a
work order, not a capability claim. It is excluded from the agent catalog and
from verified coverage.

## Competencies (from the taxonomy)

- **L1 Basic** — Explain stress, strain, elastic modulus, yield, ultimate strength and hardness, and read a tensile test.
- **L2 Intermediate** — Analyse fatigue, creep and fracture data, apply fracture mechanics, and select a material for a load case.
- **L3 Advanced** — Design against fatigue and fracture with damage tolerance, and relate microstructure to toughening mechanisms.
- **L4 Expert** — Develop failure-prediction models or new toughening strategies with validated test data.

## Prerequisites

- `mat.phase-thermodynamics`

## Promotion checklist

Replace this scaffold with a real skill, in this order:

1. Create `15-materials-engineering/<skill-name>/`.
2. Write `SKILL.md` with all 12 sections and `metadata.yaml` with
   `taxonomy_refs: [mat.mechanical-behavior]` and `status: draft`.
3. Ship at least one runnable tool and a test that fails on a plausible mistake.
4. Validate: `python3 00-governance/engineering-skill-standard/tools/validate_skill.py <dir>`.
5. Score: `python3 00-governance/engineering-skill-quality-assurance/tools/score_skill.py <dir>`.
6. Run `python3 scripts/scaffold.py`; this file disappears when the claim lands.

## Sources

- Mechanical Behavior of Materials (Courtney) (textbook)
- Deformation and Fracture Mechanics of Engineering Materials (Hertzberg) (textbook)

## Why the scaffold exists

Coverage is measured two ways: *represented* (mapped by the taxonomy) and
*executable* (backed by a validated skill). This file makes the gap explicit
without pretending it is closed.
