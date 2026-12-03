---
subdomain: chem.reaction-engineering
division: '13'
division_title: Chemical Engineering
title: Reaction Engineering
status: scaffold
prerequisites:
- chem.mass-energy-balances
- chem.thermodynamics
sources:
- name: Elements of Chemical Reaction Engineering (Fogler)
  kind: textbook
- name: Chemical Reactor Analysis and Design (Froment, Bischoff, De Wilde)
  kind: textbook
---

# Reaction Engineering (`chem.reaction-engineering`) — scaffold

This subdomain is mapped but has **no executable skill yet**. This file is a
work order, not a capability claim. It is excluded from the agent catalog and
from verified coverage.

## Competencies (from the taxonomy)

- **L1 Basic** — Explain reaction rate, order, conversion, selectivity and the difference between batch and continuous reactors.
- **L2 Intermediate** — Size CSTR/PFR reactors from kinetic data, account for heat effects, and test a rate law against experiment.
- **L3 Advanced** — Design for selectivity, catalyst deactivation and non-isothermal stability; model transport-limited reactions.
- **L4 Expert** — Develop kinetic models or reactor designs with measured yield or selectivity improvements.

## Prerequisites

- `chem.mass-energy-balances`
- `chem.thermodynamics`

## Promotion checklist

Replace this scaffold with a real skill, in this order:

1. Create `13-chemical-engineering/<skill-name>/`.
2. Write `SKILL.md` with all 12 sections and `metadata.yaml` with
   `taxonomy_refs: [chem.reaction-engineering]` and `status: draft`.
3. Ship at least one runnable tool and a test that fails on a plausible mistake.
4. Validate: `python3 00-governance/engineering-skill-standard/tools/validate_skill.py <dir>`.
5. Score: `python3 00-governance/engineering-skill-quality-assurance/tools/score_skill.py <dir>`.
6. Run `python3 scripts/scaffold.py`; this file disappears when the claim lands.

## Sources

- Elements of Chemical Reaction Engineering (Fogler) (textbook)
- Chemical Reactor Analysis and Design (Froment, Bischoff, De Wilde) (textbook)

## Why the scaffold exists

Coverage is measured two ways: *represented* (mapped by the taxonomy) and
*executable* (backed by a validated skill). This file makes the gap explicit
without pretending it is closed.
