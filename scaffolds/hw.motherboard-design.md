---
subdomain: hw.motherboard-design
division: 08
division_title: Computer Hardware
title: Motherboard and System Integration
status: scaffold
prerequisites:
- el.pcb-design
- hw.memory-systems
- ee.power-electronics
sources:
- name: High Speed Digital Design (Johnson, Graham)
  kind: textbook
- name: PCIe and USB-IF specification overviews
  kind: standard
---

# Motherboard and System Integration (`hw.motherboard-design`) — scaffold

This subdomain is mapped but has **no executable skill yet**. This file is a
work order, not a capability claim. It is excluded from the agent catalog and
from verified coverage.

## Competencies (from the taxonomy)

- **L1 Basic** — Identify major blocks (VRM, chipset, DIMM slots, I/O), read a board block diagram, and explain power sequencing.
- **L2 Intermediate** — Design a carrier board or evaluation platform with correct power delivery, decoupling and high-speed routing rules.
- **L3 Advanced** — Integrate multi-rail power, high-speed I/O and thermal constraints; debug board bring-up with measurement and firmware.
- **L4 Expert** — Define platform architectures or reference designs adopted by other product teams.

## Prerequisites

- `el.pcb-design`
- `hw.memory-systems`
- `ee.power-electronics`

## Promotion checklist

Replace this scaffold with a real skill, in this order:

1. Create `08-computer-hardware/<skill-name>/`.
2. Write `SKILL.md` with all 12 sections and `metadata.yaml` with
   `taxonomy_refs: [hw.motherboard-design]` and `status: draft`.
3. Ship at least one runnable tool and a test that fails on a plausible mistake.
4. Validate: `python3 00-governance/engineering-skill-standard/tools/validate_skill.py <dir>`.
5. Score: `python3 00-governance/engineering-skill-quality-assurance/tools/score_skill.py <dir>`.
6. Run `python3 scripts/scaffold.py`; this file disappears when the claim lands.

## Sources

- High Speed Digital Design (Johnson, Graham) (textbook)
- PCIe and USB-IF specification overviews (standard)

## Why the scaffold exists

Coverage is measured two ways: *represented* (mapped by the taxonomy) and
*executable* (backed by a validated skill). This file makes the gap explicit
without pretending it is closed.
