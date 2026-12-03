---
subdomain: chem.scale-up
division: '13'
division_title: Chemical Engineering
title: Scale-Up and Process Design
status: scaffold
prerequisites:
- chem.reaction-engineering
- chem.separations
sources:
- name: Chemical Engineering Design (Towler, Sinnott)
  kind: textbook
- name: Analysis, Synthesis, and Design of Chemical Processes (Turton et al.)
  kind: textbook
---

# Scale-Up and Process Design (`chem.scale-up`) — scaffold

This subdomain is mapped but has **no executable skill yet**. This file is a
work order, not a capability claim. It is excluded from the agent catalog and
from verified coverage.

## Competencies (from the taxonomy)

- **L1 Basic** — Explain why mixing, heat removal and residence time change with scale, and list the main scale-up risks.
- **L2 Intermediate** — Produce a process flow diagram and mass/energy balance for a pilot unit, and identify critical scale-up parameters.
- **L3 Advanced** — Design a pilot-to-plant scale-up with dimensional analysis and validated mixing/heat-transfer models.
- **L4 Expert** — Deliver a scale-up that meets throughput, purity and safety targets, with published methodology.

## Prerequisites

- `chem.reaction-engineering`
- `chem.separations`

## Promotion checklist

Replace this scaffold with a real skill, in this order:

1. Create `13-chemical-engineering/<skill-name>/`.
2. Write `SKILL.md` with all 12 sections and `metadata.yaml` with
   `taxonomy_refs: [chem.scale-up]` and `status: draft`.
3. Ship at least one runnable tool and a test that fails on a plausible mistake.
4. Validate: `python3 00-governance/engineering-skill-standard/tools/validate_skill.py <dir>`.
5. Score: `python3 00-governance/engineering-skill-quality-assurance/tools/score_skill.py <dir>`.
6. Run `python3 scripts/scaffold.py`; this file disappears when the claim lands.

## Sources

- Chemical Engineering Design (Towler, Sinnott) (textbook)
- Analysis, Synthesis, and Design of Chemical Processes (Turton et al.) (textbook)

## Why the scaffold exists

Coverage is measured two ways: *represented* (mapped by the taxonomy) and
*executable* (backed by a validated skill). This file makes the gap explicit
without pretending it is closed.
