---
subdomain: chem.process-control
division: '13'
division_title: Chemical Engineering
title: Process Control
status: scaffold
prerequisites:
- res.statistics
- sys.linux-administration
sources:
- name: Process Dynamics and Control (Seborg, Edgar, Mellichamp)
  kind: textbook
- name: Chemical Process Control (Stephanopoulos)
  kind: textbook
---

# Process Control (`chem.process-control`) — scaffold

This subdomain is mapped but has **no executable skill yet**. This file is a
work order, not a capability claim. It is excluded from the agent catalog and
from verified coverage.

## Competencies (from the taxonomy)

- **L1 Basic** — Explain feedback, setpoint, error and PID, and tune a loop on a simulated process.
- **L2 Intermediate** — Design cascade and feedforward control, identify a process model from step tests, and evaluate loop stability.
- **L3 Advanced** — Design plant-wide control and model predictive control, and handle dead time, interaction and constraint handling.
- **L4 Expert** — Develop control strategies or identification methods with measured plant performance improvement.

## Prerequisites

- `res.statistics`
- `sys.linux-administration`

## Promotion checklist

Replace this scaffold with a real skill, in this order:

1. Create `13-chemical-engineering/<skill-name>/`.
2. Write `SKILL.md` with all 12 sections and `metadata.yaml` with
   `taxonomy_refs: [chem.process-control]` and `status: draft`.
3. Ship at least one runnable tool and a test that fails on a plausible mistake.
4. Validate: `python3 00-governance/engineering-skill-standard/tools/validate_skill.py <dir>`.
5. Score: `python3 00-governance/engineering-skill-quality-assurance/tools/score_skill.py <dir>`.
6. Run `python3 scripts/scaffold.py`; this file disappears when the claim lands.

## Sources

- Process Dynamics and Control (Seborg, Edgar, Mellichamp) (textbook)
- Chemical Process Control (Stephanopoulos) (textbook)

## Why the scaffold exists

Coverage is measured two ways: *represented* (mapped by the taxonomy) and
*executable* (backed by a validated skill). This file makes the gap explicit
without pretending it is closed.
