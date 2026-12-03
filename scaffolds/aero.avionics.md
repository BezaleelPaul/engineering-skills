---
subdomain: aero.avionics
division: '12'
division_title: Aerospace Engineering
title: Avionics and Embedded Systems
status: scaffold
prerequisites:
- el.embedded-c
- sys.networking
sources:
- name: "RTCA DO-178C \u2014 Software considerations in airborne systems"
  kind: standard
- name: ARINC 429 and ARINC 653 specifications
  kind: standard
---

# Avionics and Embedded Systems (`aero.avionics`) — scaffold

This subdomain is mapped but has **no executable skill yet**. This file is a
work order, not a capability claim. It is excluded from the agent catalog and
from verified coverage.

## Competencies (from the taxonomy)

- **L1 Basic** — Explain avionics buses (ARINC 429, CAN, Ethernet), redundancy and why determinism matters.
- **L2 Intermediate** — Build a flight-computer prototype with sensor acquisition, logging and failsafe behaviour.
- **L3 Advanced** — Design redundant, partitioned avionics with timing and fault containment; verify against DO-178C objectives.
- **L4 Expert** — Develop avionics platforms or certification evidence accepted by authorities.

## Prerequisites

- `el.embedded-c`
- `sys.networking`

## Promotion checklist

Replace this scaffold with a real skill, in this order:

1. Create `12-aerospace-engineering/<skill-name>/`.
2. Write `SKILL.md` with all 12 sections and `metadata.yaml` with
   `taxonomy_refs: [aero.avionics]` and `status: draft`.
3. Ship at least one runnable tool and a test that fails on a plausible mistake.
4. Validate: `python3 00-governance/engineering-skill-standard/tools/validate_skill.py <dir>`.
5. Score: `python3 00-governance/engineering-skill-quality-assurance/tools/score_skill.py <dir>`.
6. Run `python3 scripts/scaffold.py`; this file disappears when the claim lands.

## Sources

- RTCA DO-178C — Software considerations in airborne systems (standard)
- ARINC 429 and ARINC 653 specifications (standard)

## Why the scaffold exists

Coverage is measured two ways: *represented* (mapped by the taxonomy) and
*executable* (backed by a validated skill). This file makes the gap explicit
without pretending it is closed.
