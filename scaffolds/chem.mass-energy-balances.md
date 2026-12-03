---
subdomain: chem.mass-energy-balances
division: '13'
division_title: Chemical Engineering
title: Mass and Energy Balances
status: scaffold
prerequisites:
- mech.thermodynamics
sources:
- name: Elementary Principles of Chemical Processes (Felder, Rousseau)
  kind: textbook
- name: Basic Principles and Calculations in Chemical Engineering (Himmelblau)
  kind: textbook
---

# Mass and Energy Balances (`chem.mass-energy-balances`) — scaffold

This subdomain is mapped but has **no executable skill yet**. This file is a
work order, not a capability claim. It is excluded from the agent catalog and
from verified coverage.

## Competencies (from the taxonomy)

- **L1 Basic** — Apply conservation of mass and energy to steady-state unit operations, and convert units and compositions correctly.
- **L2 Intermediate** — Solve recycle, purge and bypass balances, and build an energy balance with heats of reaction and phase change.
- **L3 Advanced** — Close balances on an entire process with uncertainty, and use them to diagnose plant data inconsistencies.
- **L4 Expert** — Develop balance methods or reconciliation techniques adopted in process design or operations.

## Prerequisites

- `mech.thermodynamics`

## Promotion checklist

Replace this scaffold with a real skill, in this order:

1. Create `13-chemical-engineering/<skill-name>/`.
2. Write `SKILL.md` with all 12 sections and `metadata.yaml` with
   `taxonomy_refs: [chem.mass-energy-balances]` and `status: draft`.
3. Ship at least one runnable tool and a test that fails on a plausible mistake.
4. Validate: `python3 00-governance/engineering-skill-standard/tools/validate_skill.py <dir>`.
5. Score: `python3 00-governance/engineering-skill-quality-assurance/tools/score_skill.py <dir>`.
6. Run `python3 scripts/scaffold.py`; this file disappears when the claim lands.

## Sources

- Elementary Principles of Chemical Processes (Felder, Rousseau) (textbook)
- Basic Principles and Calculations in Chemical Engineering (Himmelblau) (textbook)

## Why the scaffold exists

Coverage is measured two ways: *represented* (mapped by the taxonomy) and
*executable* (backed by a validated skill). This file makes the gap explicit
without pretending it is closed.
