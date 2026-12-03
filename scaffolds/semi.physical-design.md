---
subdomain: semi.physical-design
division: 09
division_title: Semiconductor Engineering
title: Physical Design
status: scaffold
prerequisites:
- semi.cmos-process
- semi.rtl-design
sources:
- name: OpenROAD flow documentation
  kind: documentation
  url: https://openroad.readthedocs.io/
- name: Digital Integrated Circuits (Rabaey, Chandrakasan, Nikolic)
  kind: textbook
---

# Physical Design (`semi.physical-design`) — scaffold

This subdomain is mapped but has **no executable skill yet**. This file is a
work order, not a capability claim. It is excluded from the agent catalog and
from verified coverage.

## Competencies (from the taxonomy)

- **L1 Basic** — Explain floorplanning, placement, clock-tree synthesis and routing, and read a timing report.
- **L2 Intermediate** — Run a small RTL-to-GDS flow, fix setup/hold violations, and check DRC/LVS cleanly.
- **L3 Advanced** — Optimise PPA across corners, handle congestion and IR drop, and make sign-off decisions with margin analysis.
- **L4 Expert** — Develop physical-design methods or tools that improve PPA or turnaround on real blocks.

## Prerequisites

- `semi.cmos-process`
- `semi.rtl-design`

## Promotion checklist

Replace this scaffold with a real skill, in this order:

1. Create `09-semiconductor-engineering/<skill-name>/`.
2. Write `SKILL.md` with all 12 sections and `metadata.yaml` with
   `taxonomy_refs: [semi.physical-design]` and `status: draft`.
3. Ship at least one runnable tool and a test that fails on a plausible mistake.
4. Validate: `python3 00-governance/engineering-skill-standard/tools/validate_skill.py <dir>`.
5. Score: `python3 00-governance/engineering-skill-quality-assurance/tools/score_skill.py <dir>`.
6. Run `python3 scripts/scaffold.py`; this file disappears when the claim lands.

## Sources

- OpenROAD flow documentation (documentation) — https://openroad.readthedocs.io/
- Digital Integrated Circuits (Rabaey, Chandrakasan, Nikolic) (textbook)

## Why the scaffold exists

Coverage is measured two ways: *represented* (mapped by the taxonomy) and
*executable* (backed by a validated skill). This file makes the gap explicit
without pretending it is closed.
