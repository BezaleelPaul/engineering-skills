---
subdomain: chem.transport-phenomena
division: '13'
division_title: Chemical Engineering
title: Transport Phenomena
status: scaffold
prerequisites:
- mech.fluid-mechanics
- chem.thermodynamics
sources:
- name: Transport Phenomena (Bird, Stewart, Lightfoot)
  kind: textbook
- name: "Heat Transfer (Incropera et al.) \u2014 chemical process context"
  kind: textbook
---

# Transport Phenomena (`chem.transport-phenomena`) — scaffold

This subdomain is mapped but has **no executable skill yet**. This file is a
work order, not a capability claim. It is excluded from the agent catalog and
from verified coverage.

## Competencies (from the taxonomy)

- **L1 Basic** — Explain diffusion, conduction, convection and the analogy between momentum, heat and mass transfer.
- **L2 Intermediate** — Solve 1D transport problems, estimate transfer coefficients, and size a heat exchanger or packed bed.
- **L3 Advanced** — Solve coupled multi-dimensional transport with reaction, and validate against experiment or CFD.
- **L4 Expert** — Develop transport models or correlations adopted for a class of systems, with measured accuracy.

## Prerequisites

- `mech.fluid-mechanics`
- `chem.thermodynamics`

## Promotion checklist

Replace this scaffold with a real skill, in this order:

1. Create `13-chemical-engineering/<skill-name>/`.
2. Write `SKILL.md` with all 12 sections and `metadata.yaml` with
   `taxonomy_refs: [chem.transport-phenomena]` and `status: draft`.
3. Ship at least one runnable tool and a test that fails on a plausible mistake.
4. Validate: `python3 00-governance/engineering-skill-standard/tools/validate_skill.py <dir>`.
5. Score: `python3 00-governance/engineering-skill-quality-assurance/tools/score_skill.py <dir>`.
6. Run `python3 scripts/scaffold.py`; this file disappears when the claim lands.

## Sources

- Transport Phenomena (Bird, Stewart, Lightfoot) (textbook)
- Heat Transfer (Incropera et al.) — chemical process context (textbook)

## Why the scaffold exists

Coverage is measured two ways: *represented* (mapped by the taxonomy) and
*executable* (backed by a validated skill). This file makes the gap explicit
without pretending it is closed.
