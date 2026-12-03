---
subdomain: chem.thermodynamics
division: '13'
division_title: Chemical Engineering
title: Chemical Thermodynamics
status: scaffold
prerequisites:
- xd.applied-physics
sources:
- name: Introduction to Chemical Engineering Thermodynamics (Smith, Van Ness, Abbott)
  kind: textbook
- name: Molecular Thermodynamics of Fluid-Phase Equilibria (Prausnitz et al.)
  kind: textbook
---

# Chemical Thermodynamics (`chem.thermodynamics`) — scaffold

This subdomain is mapped but has **no executable skill yet**. This file is a
work order, not a capability claim. It is excluded from the agent catalog and
from verified coverage.

## Competencies (from the taxonomy)

- **L1 Basic** — Explain enthalpy, entropy, Gibbs free energy and phase equilibrium qualitatively, and read a phase diagram.
- **L2 Intermediate** — Compute equilibrium compositions and activity coefficients, and use an equation of state within its validity.
- **L3 Advanced** — Model non-ideal mixtures, chemical equilibrium at high pressure, and phase behaviour for process design.
- **L4 Expert** — Develop thermodynamic models or measurements that improve prediction of real mixtures.

## Prerequisites

- `xd.applied-physics`

## Promotion checklist

Replace this scaffold with a real skill, in this order:

1. Create `13-chemical-engineering/<skill-name>/`.
2. Write `SKILL.md` with all 12 sections and `metadata.yaml` with
   `taxonomy_refs: [chem.thermodynamics]` and `status: draft`.
3. Ship at least one runnable tool and a test that fails on a plausible mistake.
4. Validate: `python3 00-governance/engineering-skill-standard/tools/validate_skill.py <dir>`.
5. Score: `python3 00-governance/engineering-skill-quality-assurance/tools/score_skill.py <dir>`.
6. Run `python3 scripts/scaffold.py`; this file disappears when the claim lands.

## Sources

- Introduction to Chemical Engineering Thermodynamics (Smith, Van Ness, Abbott) (textbook)
- Molecular Thermodynamics of Fluid-Phase Equilibria (Prausnitz et al.) (textbook)

## Why the scaffold exists

Coverage is measured two ways: *represented* (mapped by the taxonomy) and
*executable* (backed by a validated skill). This file makes the gap explicit
without pretending it is closed.
