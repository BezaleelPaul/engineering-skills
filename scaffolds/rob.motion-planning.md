---
subdomain: rob.motion-planning
division: '11'
division_title: Robotics Engineering
title: Motion Planning
status: scaffold
prerequisites:
- cs.algorithms
- rob.kinematics
sources:
- name: Planning Algorithms (LaValle)
  kind: open-textbook
  url: http://lavalle.pl/planning/
- name: Principles of Robot Motion (Choset et al.)
  kind: textbook
---

# Motion Planning (`rob.motion-planning`) — scaffold

This subdomain is mapped but has **no executable skill yet**. This file is a
work order, not a capability claim. It is excluded from the agent catalog and
from verified coverage.

## Competencies (from the taxonomy)

- **L1 Basic** — Explain configuration space, obstacles and the difference between global and local planning.
- **L2 Intermediate** — Implement A* and RRT on a grid or arm, and validate paths for collision and feasibility.
- **L3 Advanced** — Design planning for high-dimensional or dynamic environments, and optimise trajectories under kinodynamic constraints.
- **L4 Expert** — Develop planners or benchmarks with demonstrated success-rate or latency improvements.

## Prerequisites

- `cs.algorithms`
- `rob.kinematics`

## Promotion checklist

Replace this scaffold with a real skill, in this order:

1. Create `11-robotics-engineering/<skill-name>/`.
2. Write `SKILL.md` with all 12 sections and `metadata.yaml` with
   `taxonomy_refs: [rob.motion-planning]` and `status: draft`.
3. Ship at least one runnable tool and a test that fails on a plausible mistake.
4. Validate: `python3 00-governance/engineering-skill-standard/tools/validate_skill.py <dir>`.
5. Score: `python3 00-governance/engineering-skill-quality-assurance/tools/score_skill.py <dir>`.
6. Run `python3 scripts/scaffold.py`; this file disappears when the claim lands.

## Sources

- Planning Algorithms (LaValle) (open-textbook) — http://lavalle.pl/planning/
- Principles of Robot Motion (Choset et al.) (textbook)

## Why the scaffold exists

Coverage is measured two ways: *represented* (mapped by the taxonomy) and
*executable* (backed by a validated skill). This file makes the gap explicit
without pretending it is closed.
