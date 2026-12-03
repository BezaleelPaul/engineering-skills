---
subdomain: mech.manufacturing
division: '10'
division_title: Mechanical Engineering
title: Manufacturing Processes
status: scaffold
prerequisites:
- mech.cad
- mech.materials-mechanics
sources:
- name: Manufacturing Engineering and Technology (Kalpakjian, Schmid)
  kind: textbook
- name: "ASM Handbook \u2014 Volume 16: Machining"
  kind: reference
---

# Manufacturing Processes (`mech.manufacturing`) — scaffold

This subdomain is mapped but has **no executable skill yet**. This file is a
work order, not a capability claim. It is excluded from the agent catalog and
from verified coverage.

## Competencies (from the taxonomy)

- **L1 Basic** — Explain machining, casting, molding, sheet metal and additive processes, and their tolerances and cost drivers.
- **L2 Intermediate** — Choose a process for a part, design for it, and specify inspection criteria that match the process capability.
- **L3 Advanced** — Design for production volume, tooling and assembly; analyse cost, cycle time and defect modes.
- **L4 Expert** — Develop manufacturing processes or DFM methods with measured yield, cost or lead-time improvements.

## Prerequisites

- `mech.cad`
- `mech.materials-mechanics`

## Promotion checklist

Replace this scaffold with a real skill, in this order:

1. Create `10-mechanical-engineering/<skill-name>/`.
2. Write `SKILL.md` with all 12 sections and `metadata.yaml` with
   `taxonomy_refs: [mech.manufacturing]` and `status: draft`.
3. Ship at least one runnable tool and a test that fails on a plausible mistake.
4. Validate: `python3 00-governance/engineering-skill-standard/tools/validate_skill.py <dir>`.
5. Score: `python3 00-governance/engineering-skill-quality-assurance/tools/score_skill.py <dir>`.
6. Run `python3 scripts/scaffold.py`; this file disappears when the claim lands.

## Sources

- Manufacturing Engineering and Technology (Kalpakjian, Schmid) (textbook)
- ASM Handbook — Volume 16: Machining (reference)

## Why the scaffold exists

Coverage is measured two ways: *represented* (mapped by the taxonomy) and
*executable* (backed by a validated skill). This file makes the gap explicit
without pretending it is closed.
