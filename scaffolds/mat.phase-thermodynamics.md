---
subdomain: mat.phase-thermodynamics
division: '15'
division_title: Materials Engineering
title: Phase Equilibria and Transformations
status: scaffold
prerequisites:
- mat.crystal-structure
- chem.thermodynamics
sources:
- name: Phase Transformations in Metals and Alloys (Porter, Easterling, Sherif)
  kind: textbook
- name: Thermodynamics of Materials (Gaskell)
  kind: textbook
---

# Phase Equilibria and Transformations (`mat.phase-thermodynamics`) — scaffold

This subdomain is mapped but has **no executable skill yet**. This file is a
work order, not a capability claim. It is excluded from the agent catalog and
from verified coverage.

## Competencies (from the taxonomy)

- **L1 Basic** — Read binary phase diagrams, identify phases and apply the lever rule.
- **L2 Intermediate** — Interpret TTT/CCT diagrams, predict microstructures from cooling paths, and compute driving forces for transformation.
- **L3 Advanced** — Model multicomponent equilibria, diffusion-controlled transformations and precipitation kinetics.
- **L4 Expert** — Develop thermodynamic/kinetic models or new alloy design rules validated by experiment.

## Prerequisites

- `mat.crystal-structure`
- `chem.thermodynamics`

## Promotion checklist

Replace this scaffold with a real skill, in this order:

1. Create `15-materials-engineering/<skill-name>/`.
2. Write `SKILL.md` with all 12 sections and `metadata.yaml` with
   `taxonomy_refs: [mat.phase-thermodynamics]` and `status: draft`.
3. Ship at least one runnable tool and a test that fails on a plausible mistake.
4. Validate: `python3 00-governance/engineering-skill-standard/tools/validate_skill.py <dir>`.
5. Score: `python3 00-governance/engineering-skill-quality-assurance/tools/score_skill.py <dir>`.
6. Run `python3 scripts/scaffold.py`; this file disappears when the claim lands.

## Sources

- Phase Transformations in Metals and Alloys (Porter, Easterling, Sherif) (textbook)
- Thermodynamics of Materials (Gaskell) (textbook)

## Why the scaffold exists

Coverage is measured two ways: *represented* (mapped by the taxonomy) and
*executable* (backed by a validated skill). This file makes the gap explicit
without pretending it is closed.
