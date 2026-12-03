---
subdomain: hw.thermal-mechanical
division: 08
division_title: Computer Hardware
title: Thermal and Mechanical Design
status: scaffold
prerequisites:
- mech.thermodynamics
- mech.fluid-mechanics
sources:
- name: Fundamentals of Heat and Mass Transfer (Incropera et al.)
  kind: textbook
- name: JEDEC thermal measurement standards (JESD51)
  kind: standard
---

# Thermal and Mechanical Design (`hw.thermal-mechanical`) — scaffold

This subdomain is mapped but has **no executable skill yet**. This file is a
work order, not a capability claim. It is excluded from the agent catalog and
from verified coverage.

## Competencies (from the taxonomy)

- **L1 Basic** — Explain heat transfer modes, thermal resistance and why airflow and mounting matter.
- **L2 Intermediate** — Size a heatsink/fan for a power budget, measure junction temperature, and design a chassis that meets thermal limits.
- **L3 Advanced** — Model thermal paths and mechanical stress, design for shock/vibration and validate with environmental testing.
- **L4 Expert** — Develop cooling or packaging approaches that set new density or reliability benchmarks.

## Prerequisites

- `mech.thermodynamics`
- `mech.fluid-mechanics`

## Promotion checklist

Replace this scaffold with a real skill, in this order:

1. Create `08-computer-hardware/<skill-name>/`.
2. Write `SKILL.md` with all 12 sections and `metadata.yaml` with
   `taxonomy_refs: [hw.thermal-mechanical]` and `status: draft`.
3. Ship at least one runnable tool and a test that fails on a plausible mistake.
4. Validate: `python3 00-governance/engineering-skill-standard/tools/validate_skill.py <dir>`.
5. Score: `python3 00-governance/engineering-skill-quality-assurance/tools/score_skill.py <dir>`.
6. Run `python3 scripts/scaffold.py`; this file disappears when the claim lands.

## Sources

- Fundamentals of Heat and Mass Transfer (Incropera et al.) (textbook)
- JEDEC thermal measurement standards (JESD51) (standard)

## Why the scaffold exists

Coverage is measured two ways: *represented* (mapped by the taxonomy) and
*executable* (backed by a validated skill). This file makes the gap explicit
without pretending it is closed.
