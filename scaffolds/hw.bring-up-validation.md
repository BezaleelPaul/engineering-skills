---
subdomain: hw.bring-up-validation
division: 08
division_title: Computer Hardware
title: Board Bring-Up and Validation
status: scaffold
prerequisites:
- hw.motherboard-design
- el.hardware-verification
sources:
- name: Hardware Bring-up and Debug (application notes, TI/NXP)
  kind: reference
- name: "IPC-A-610 \u2014 acceptability of electronic assemblies"
  kind: standard
---

# Board Bring-Up and Validation (`hw.bring-up-validation`) — scaffold

This subdomain is mapped but has **no executable skill yet**. This file is a
work order, not a capability claim. It is excluded from the agent catalog and
from verified coverage.

## Competencies (from the taxonomy)

- **L1 Basic** — Power a board safely, check rails with a multimeter, and connect a debugger to read device IDs.
- **L2 Intermediate** — Bring up clocks, memory and a console from scratch; write a test plan covering power, buses and thermal limits.
- **L3 Advanced** — Debug marginal failures (signal integrity, timing, power sequencing) and design production test coverage.
- **L4 Expert** — Create bring-up methodologies or validation platforms that cut time-to-first-boot and field escapes with measured evidence.

## Prerequisites

- `hw.motherboard-design`
- `el.hardware-verification`

## Promotion checklist

Replace this scaffold with a real skill, in this order:

1. Create `08-computer-hardware/<skill-name>/`.
2. Write `SKILL.md` with all 12 sections and `metadata.yaml` with
   `taxonomy_refs: [hw.bring-up-validation]` and `status: draft`.
3. Ship at least one runnable tool and a test that fails on a plausible mistake.
4. Validate: `python3 00-governance/engineering-skill-standard/tools/validate_skill.py <dir>`.
5. Score: `python3 00-governance/engineering-skill-quality-assurance/tools/score_skill.py <dir>`.
6. Run `python3 scripts/scaffold.py`; this file disappears when the claim lands.

## Sources

- Hardware Bring-up and Debug (application notes, TI/NXP) (reference)
- IPC-A-610 — acceptability of electronic assemblies (standard)

## Why the scaffold exists

Coverage is measured two ways: *represented* (mapped by the taxonomy) and
*executable* (backed by a validated skill). This file makes the gap explicit
without pretending it is closed.
