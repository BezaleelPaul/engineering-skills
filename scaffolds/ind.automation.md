---
subdomain: ind.automation
division: '16'
division_title: Industrial Engineering
title: Industrial Automation
status: scaffold
prerequisites:
- el.microcontrollers
- sys.linux-administration
sources:
- name: Programmable Logic Controllers (Bolton)
  kind: textbook
- name: "IEC 61131-3 \u2014 PLC programming languages"
  kind: standard
---

# Industrial Automation (`ind.automation`) — scaffold

This subdomain is mapped but has **no executable skill yet**. This file is a
work order, not a capability claim. It is excluded from the agent catalog and
from verified coverage.

## Competencies (from the taxonomy)

- **L1 Basic** — Explain PLCs, sensors, actuators and the scan cycle, and read a ladder diagram.
- **L2 Intermediate** — Program a PLC sequence with interlocks and safety, and commission a sensor/actuator loop.
- **L3 Advanced** — Design a cell with safety-rated controls, HMI and traceability; integrate robots and conveyors.
- **L4 Expert** — Develop automation architectures or standards with measured throughput and safety gains.

## Prerequisites

- `el.microcontrollers`
- `sys.linux-administration`

## Promotion checklist

Replace this scaffold with a real skill, in this order:

1. Create `16-industrial-engineering/<skill-name>/`.
2. Write `SKILL.md` with all 12 sections and `metadata.yaml` with
   `taxonomy_refs: [ind.automation]` and `status: draft`.
3. Ship at least one runnable tool and a test that fails on a plausible mistake.
4. Validate: `python3 00-governance/engineering-skill-standard/tools/validate_skill.py <dir>`.
5. Score: `python3 00-governance/engineering-skill-quality-assurance/tools/score_skill.py <dir>`.
6. Run `python3 scripts/scaffold.py`; this file disappears when the claim lands.

## Sources

- Programmable Logic Controllers (Bolton) (textbook)
- IEC 61131-3 — PLC programming languages (standard)

## Why the scaffold exists

Coverage is measured two ways: *represented* (mapped by the taxonomy) and
*executable* (backed by a validated skill). This file makes the gap explicit
without pretending it is closed.
