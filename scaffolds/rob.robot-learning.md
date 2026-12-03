---
subdomain: rob.robot-learning
division: '11'
division_title: Robotics Engineering
title: Robot Learning
status: scaffold
prerequisites:
- ai.reinforcement-learning
- rob.dynamics-control
sources:
- name: 'Reinforcement Learning: An Introduction (Sutton, Barto)'
  kind: open-textbook
  url: http://incompleteideas.net/book/the-book-2nd.html
- name: "ACT / ALOHA \u2014 Learning Fine-Grained Bimanual Manipulation"
  kind: paper
---

# Robot Learning (`rob.robot-learning`) — scaffold

This subdomain is mapped but has **no executable skill yet**. This file is a
work order, not a capability claim. It is excluded from the agent catalog and
from verified coverage.

## Competencies (from the taxonomy)

- **L1 Basic** — Explain imitation and reinforcement learning for robots, and run a policy in simulation.
- **L2 Intermediate** — Train a visuomotor policy on demonstrations, evaluate success rate across seeds, and diagnose distribution shift.
- **L3 Advanced** — Design sim-to-real pipelines, domain randomisation and data collection strategies; measure real-world transfer.
- **L4 Expert** — Publish methods or benchmarks that advance real-world manipulation or locomotion capability.

## Prerequisites

- `ai.reinforcement-learning`
- `rob.dynamics-control`

## Promotion checklist

Replace this scaffold with a real skill, in this order:

1. Create `11-robotics-engineering/<skill-name>/`.
2. Write `SKILL.md` with all 12 sections and `metadata.yaml` with
   `taxonomy_refs: [rob.robot-learning]` and `status: draft`.
3. Ship at least one runnable tool and a test that fails on a plausible mistake.
4. Validate: `python3 00-governance/engineering-skill-standard/tools/validate_skill.py <dir>`.
5. Score: `python3 00-governance/engineering-skill-quality-assurance/tools/score_skill.py <dir>`.
6. Run `python3 scripts/scaffold.py`; this file disappears when the claim lands.

## Sources

- Reinforcement Learning: An Introduction (Sutton, Barto) (open-textbook) — http://incompleteideas.net/book/the-book-2nd.html
- ACT / ALOHA — Learning Fine-Grained Bimanual Manipulation (paper)

## Why the scaffold exists

Coverage is measured two ways: *represented* (mapped by the taxonomy) and
*executable* (backed by a validated skill). This file makes the gap explicit
without pretending it is closed.
