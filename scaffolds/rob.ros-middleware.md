---
subdomain: rob.ros-middleware
division: '11'
division_title: Robotics Engineering
title: ROS 2 and Robot Middleware
status: scaffold
prerequisites:
- sys.linux-administration
- cs.concurrency
sources:
- name: ROS 2 documentation
  kind: documentation
  url: https://docs.ros.org/en/rolling/
- name: ROS 2 Design (index.ros.org design papers)
  kind: reference
---

# ROS 2 and Robot Middleware (`rob.ros-middleware`) — scaffold

This subdomain is mapped but has **no executable skill yet**. This file is a
work order, not a capability claim. It is excluded from the agent catalog and
from verified coverage.

## Competencies (from the taxonomy)

- **L1 Basic** — Create a ROS 2 package with nodes, topics and parameters, and launch a multi-node system.
- **L2 Intermediate** — Design services/actions, configure QoS, and build a reproducible workspace with tests and launch files.
- **L3 Advanced** — Design multi-robot or real-time systems, profile DDS traffic, and harden lifecycle and failure handling.
- **L4 Expert** — Contribute middleware or tooling adopted by the ROS community, with measured reliability gains.

## Prerequisites

- `sys.linux-administration`
- `cs.concurrency`

## Promotion checklist

Replace this scaffold with a real skill, in this order:

1. Create `11-robotics-engineering/<skill-name>/`.
2. Write `SKILL.md` with all 12 sections and `metadata.yaml` with
   `taxonomy_refs: [rob.ros-middleware]` and `status: draft`.
3. Ship at least one runnable tool and a test that fails on a plausible mistake.
4. Validate: `python3 00-governance/engineering-skill-standard/tools/validate_skill.py <dir>`.
5. Score: `python3 00-governance/engineering-skill-quality-assurance/tools/score_skill.py <dir>`.
6. Run `python3 scripts/scaffold.py`; this file disappears when the claim lands.

## Sources

- ROS 2 documentation (documentation) — https://docs.ros.org/en/rolling/
- ROS 2 Design (index.ros.org design papers) (reference)

## Why the scaffold exists

Coverage is measured two ways: *represented* (mapped by the taxonomy) and
*executable* (backed by a validated skill). This file makes the gap explicit
without pretending it is closed.
