---
subdomain: mech.statics-dynamics
division: '10'
division_title: Mechanical Engineering
title: Statics and Dynamics
status: scaffold
prerequisites:
- xd.applied-physics
sources:
- name: 'Engineering Mechanics: Statics and Dynamics (Hibbeler)'
  kind: textbook
- name: MIT OCW 8.01 Classical Mechanics
  kind: course
---

# Statics and Dynamics (`mech.statics-dynamics`) — scaffold

This subdomain is mapped but has **no executable skill yet**. This file is a
work order, not a capability claim. It is excluded from the agent catalog and
from verified coverage.

## Competencies (from the taxonomy)

- **L1 Basic** — Draw free-body diagrams, solve equilibrium problems, and compute motion under constant acceleration.
- **L2 Intermediate** — Analyse multi-body systems, trusses and frames, and solve dynamics problems with energy and momentum methods.
- **L3 Advanced** — Model vibrations, damping and transient loads; derive equations of motion for coupled systems.
- **L4 Expert** — Develop new analytical or experimental methods in mechanics, validated against physical measurement.

## Prerequisites

- `xd.applied-physics`

## Promotion checklist

Replace this scaffold with a real skill, in this order:

1. Create `10-mechanical-engineering/<skill-name>/`.
2. Write `SKILL.md` with all 12 sections and `metadata.yaml` with
   `taxonomy_refs: [mech.statics-dynamics]` and `status: draft`.
3. Ship at least one runnable tool and a test that fails on a plausible mistake.
4. Validate: `python3 00-governance/engineering-skill-standard/tools/validate_skill.py <dir>`.
5. Score: `python3 00-governance/engineering-skill-quality-assurance/tools/score_skill.py <dir>`.
6. Run `python3 scripts/scaffold.py`; this file disappears when the claim lands.

## Sources

- Engineering Mechanics: Statics and Dynamics (Hibbeler) (textbook)
- MIT OCW 8.01 Classical Mechanics (course)

## Why the scaffold exists

Coverage is measured two ways: *represented* (mapped by the taxonomy) and
*executable* (backed by a validated skill). This file makes the gap explicit
without pretending it is closed.
