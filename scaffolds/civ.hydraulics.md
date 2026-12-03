---
subdomain: civ.hydraulics
division: '14'
division_title: Civil Engineering
title: Hydraulics and Water Systems
status: scaffold
prerequisites:
- mech.fluid-mechanics
sources:
- name: Open-Channel Hydraulics (Chow)
  kind: textbook
- name: Water Supply and Pollution Control (Viessman, Hammer)
  kind: textbook
---

# Hydraulics and Water Systems (`civ.hydraulics`) — scaffold

This subdomain is mapped but has **no executable skill yet**. This file is a
work order, not a capability claim. It is excluded from the agent catalog and
from verified coverage.

## Competencies (from the taxonomy)

- **L1 Basic** — Apply continuity and energy equations to pipes and open channels, and compute head loss.
- **L2 Intermediate** — Design a water distribution or drainage system, size pumps and channels, and check flood capacity.
- **L3 Advanced** — Model unsteady flow and urban drainage, design for storm events, and evaluate resilience.
- **L4 Expert** — Develop hydraulic models or designs with validated performance under real events.

## Prerequisites

- `mech.fluid-mechanics`

## Promotion checklist

Replace this scaffold with a real skill, in this order:

1. Create `14-civil-engineering/<skill-name>/`.
2. Write `SKILL.md` with all 12 sections and `metadata.yaml` with
   `taxonomy_refs: [civ.hydraulics]` and `status: draft`.
3. Ship at least one runnable tool and a test that fails on a plausible mistake.
4. Validate: `python3 00-governance/engineering-skill-standard/tools/validate_skill.py <dir>`.
5. Score: `python3 00-governance/engineering-skill-quality-assurance/tools/score_skill.py <dir>`.
6. Run `python3 scripts/scaffold.py`; this file disappears when the claim lands.

## Sources

- Open-Channel Hydraulics (Chow) (textbook)
- Water Supply and Pollution Control (Viessman, Hammer) (textbook)

## Why the scaffold exists

Coverage is measured two ways: *represented* (mapped by the taxonomy) and
*executable* (backed by a validated skill). This file makes the gap explicit
without pretending it is closed.
