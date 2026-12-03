---
subdomain: semi.packaging
division: 09
division_title: Semiconductor Engineering
title: Packaging and Assembly
status: scaffold
prerequisites:
- semi.cmos-process
- hw.thermal-mechanical
sources:
- name: Fundamentals of Microsystems Packaging (Tummala)
  kind: textbook
- name: JEDEC package and reliability standards (JESD22)
  kind: standard
---

# Packaging and Assembly (`semi.packaging`) — scaffold

This subdomain is mapped but has **no executable skill yet**. This file is a
work order, not a capability claim. It is excluded from the agent catalog and
from verified coverage.

## Competencies (from the taxonomy)

- **L1 Basic** — Explain wire bond vs flip-chip, package types, thermal paths and the purpose of underfill.
- **L2 Intermediate** — Select a package for power, thermal and signal requirements, and read a package datasheet and footprint.
- **L3 Advanced** — Design for thermal cycling, warpage and high-speed signal escape; validate with thermal and mechanical measurement.
- **L4 Expert** — Develop packaging or heterogeneous-integration approaches with measured reliability or density gains.

## Prerequisites

- `semi.cmos-process`
- `hw.thermal-mechanical`

## Promotion checklist

Replace this scaffold with a real skill, in this order:

1. Create `09-semiconductor-engineering/<skill-name>/`.
2. Write `SKILL.md` with all 12 sections and `metadata.yaml` with
   `taxonomy_refs: [semi.packaging]` and `status: draft`.
3. Ship at least one runnable tool and a test that fails on a plausible mistake.
4. Validate: `python3 00-governance/engineering-skill-standard/tools/validate_skill.py <dir>`.
5. Score: `python3 00-governance/engineering-skill-quality-assurance/tools/score_skill.py <dir>`.
6. Run `python3 scripts/scaffold.py`; this file disappears when the claim lands.

## Sources

- Fundamentals of Microsystems Packaging (Tummala) (textbook)
- JEDEC package and reliability standards (JESD22) (standard)

## Why the scaffold exists

Coverage is measured two ways: *represented* (mapped by the taxonomy) and
*executable* (backed by a validated skill). This file makes the gap explicit
without pretending it is closed.
