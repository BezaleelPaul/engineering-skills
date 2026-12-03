---
subdomain: ind.simulation
division: '16'
division_title: Industrial Engineering
title: Discrete-Event Simulation
status: scaffold
prerequisites:
- res.statistics
- ind.operations-research
sources:
- name: Simulation Modeling and Analysis (Law)
  kind: textbook
- name: Discrete-Event System Simulation (Banks et al.)
  kind: textbook
---

# Discrete-Event Simulation (`ind.simulation`) — scaffold

This subdomain is mapped but has **no executable skill yet**. This file is a
work order, not a capability claim. It is excluded from the agent catalog and
from verified coverage.

## Competencies (from the taxonomy)

- **L1 Basic** — Explain entities, queues, events and random sampling, and run a simple simulation model.
- **L2 Intermediate** — Build and validate a model of a process, run replications, and report confidence intervals.
- **L3 Advanced** — Design experiments on a simulation, calibrate to real data, and support a capacity decision.
- **L4 Expert** — Develop simulation methods or validation frameworks with measured decision impact.

## Prerequisites

- `res.statistics`
- `ind.operations-research`

## Promotion checklist

Replace this scaffold with a real skill, in this order:

1. Create `16-industrial-engineering/<skill-name>/`.
2. Write `SKILL.md` with all 12 sections and `metadata.yaml` with
   `taxonomy_refs: [ind.simulation]` and `status: draft`.
3. Ship at least one runnable tool and a test that fails on a plausible mistake.
4. Validate: `python3 00-governance/engineering-skill-standard/tools/validate_skill.py <dir>`.
5. Score: `python3 00-governance/engineering-skill-quality-assurance/tools/score_skill.py <dir>`.
6. Run `python3 scripts/scaffold.py`; this file disappears when the claim lands.

## Sources

- Simulation Modeling and Analysis (Law) (textbook)
- Discrete-Event System Simulation (Banks et al.) (textbook)

## Why the scaffold exists

Coverage is measured two ways: *represented* (mapped by the taxonomy) and
*executable* (backed by a validated skill). This file makes the gap explicit
without pretending it is closed.
