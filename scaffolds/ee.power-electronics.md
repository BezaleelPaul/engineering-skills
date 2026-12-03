---
subdomain: ee.power-electronics
division: '06'
division_title: Electrical Engineering
title: Power Electronics
status: scaffold
prerequisites:
- ee.analog-electronics
- ee.magnetics
sources:
- name: Fundamentals of Power Electronics (Erickson, Maksimovic)
  kind: textbook
- name: TI Power Supply Design resources
  kind: reference
  url: https://www.ti.com/power-management/overview.html
---

# Power Electronics (`ee.power-electronics`) — scaffold

This subdomain is mapped but has **no executable skill yet**. This file is a
work order, not a capability claim. It is excluded from the agent catalog and
from verified coverage.

## Competencies (from the taxonomy)

- **L1 Basic** — Explain switching converters (buck, boost), duty cycle, ripple and the role of inductors and capacitors.
- **L2 Intermediate** — Design and test a DC-DC converter or inverter stage, select switches and magnetics, and measure efficiency and thermal rise.
- **L3 Advanced** — Design for EMC, transient response, isolation and fault tolerance; model losses and validate with measurement.
- **L4 Expert** — Develop converter topologies or control methods with peer-reviewed efficiency or density gains.

## Prerequisites

- `ee.analog-electronics`
- `ee.magnetics`

## Promotion checklist

Replace this scaffold with a real skill, in this order:

1. Create `06-electrical-engineering/<skill-name>/`.
2. Write `SKILL.md` with all 12 sections and `metadata.yaml` with
   `taxonomy_refs: [ee.power-electronics]` and `status: draft`.
3. Ship at least one runnable tool and a test that fails on a plausible mistake.
4. Validate: `python3 00-governance/engineering-skill-standard/tools/validate_skill.py <dir>`.
5. Score: `python3 00-governance/engineering-skill-quality-assurance/tools/score_skill.py <dir>`.
6. Run `python3 scripts/scaffold.py`; this file disappears when the claim lands.

## Sources

- Fundamentals of Power Electronics (Erickson, Maksimovic) (textbook)
- TI Power Supply Design resources (reference) — https://www.ti.com/power-management/overview.html

## Why the scaffold exists

Coverage is measured two ways: *represented* (mapped by the taxonomy) and
*executable* (backed by a validated skill). This file makes the gap explicit
without pretending it is closed.
