---
subdomain: ee.analog-electronics
division: '06'
division_title: Electrical Engineering
title: Analog Electronics
status: scaffold
prerequisites:
- ee.circuit-fundamentals
sources:
- name: Microelectronic Circuits (Sedra, Smith)
  kind: textbook
- name: Analog Integrated Circuit Design (Carusone, Johns, Martin)
  kind: textbook
---

# Analog Electronics (`ee.analog-electronics`) — scaffold

This subdomain is mapped but has **no executable skill yet**. This file is a
work order, not a capability claim. It is excluded from the agent catalog and
from verified coverage.

## Competencies (from the taxonomy)

- **L1 Basic** — Bias a diode, BJT and MOSFET, and explain operating regions, gain and the purpose of decoupling.
- **L2 Intermediate** — Design and build single/multi-stage amplifiers and filters to a specification, and measure gain, bandwidth and distortion.
- **L3 Advanced** — Design low-noise, low-power or high-speed analog blocks, and analyse stability, offset, PSRR and thermal effects.
- **L4 Expert** — Create analog topologies or design methods with measured performance beyond published state of the art.

## Prerequisites

- `ee.circuit-fundamentals`

## Promotion checklist

Replace this scaffold with a real skill, in this order:

1. Create `06-electrical-engineering/<skill-name>/`.
2. Write `SKILL.md` with all 12 sections and `metadata.yaml` with
   `taxonomy_refs: [ee.analog-electronics]` and `status: draft`.
3. Ship at least one runnable tool and a test that fails on a plausible mistake.
4. Validate: `python3 00-governance/engineering-skill-standard/tools/validate_skill.py <dir>`.
5. Score: `python3 00-governance/engineering-skill-quality-assurance/tools/score_skill.py <dir>`.
6. Run `python3 scripts/scaffold.py`; this file disappears when the claim lands.

## Sources

- Microelectronic Circuits (Sedra, Smith) (textbook)
- Analog Integrated Circuit Design (Carusone, Johns, Martin) (textbook)

## Why the scaffold exists

Coverage is measured two ways: *represented* (mapped by the taxonomy) and
*executable* (backed by a validated skill). This file makes the gap explicit
without pretending it is closed.
