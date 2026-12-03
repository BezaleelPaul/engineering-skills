---
subdomain: ee.electric-machines
division: '06'
division_title: Electrical Engineering
title: Electric Machines and Drives
status: scaffold
prerequisites:
- ee.magnetics
- ee.power-electronics
sources:
- name: Electric Machinery (Fitzgerald, Kingsley, Umans)
  kind: textbook
- name: Modern Power Electronics and AC Drives (Bose)
  kind: textbook
---

# Electric Machines and Drives (`ee.electric-machines`) — scaffold

This subdomain is mapped but has **no executable skill yet**. This file is a
work order, not a capability claim. It is excluded from the agent catalog and
from verified coverage.

## Competencies (from the taxonomy)

- **L1 Basic** — Explain how DC and induction motors produce torque, and read a motor datasheet (torque, current, speed).
- **L2 Intermediate** — Select a motor and drive for a load, implement basic speed/current control, and measure torque-speed behaviour.
- **L3 Advanced** — Design field-oriented control, model losses and thermal limits, and tune a drive for efficiency and dynamic response.
- **L4 Expert** — Contribute new machine designs or control strategies with measured efficiency or power-density improvements.

## Prerequisites

- `ee.magnetics`
- `ee.power-electronics`

## Promotion checklist

Replace this scaffold with a real skill, in this order:

1. Create `06-electrical-engineering/<skill-name>/`.
2. Write `SKILL.md` with all 12 sections and `metadata.yaml` with
   `taxonomy_refs: [ee.electric-machines]` and `status: draft`.
3. Ship at least one runnable tool and a test that fails on a plausible mistake.
4. Validate: `python3 00-governance/engineering-skill-standard/tools/validate_skill.py <dir>`.
5. Score: `python3 00-governance/engineering-skill-quality-assurance/tools/score_skill.py <dir>`.
6. Run `python3 scripts/scaffold.py`; this file disappears when the claim lands.

## Sources

- Electric Machinery (Fitzgerald, Kingsley, Umans) (textbook)
- Modern Power Electronics and AC Drives (Bose) (textbook)

## Why the scaffold exists

Coverage is measured two ways: *represented* (mapped by the taxonomy) and
*executable* (backed by a validated skill). This file makes the gap explicit
without pretending it is closed.
