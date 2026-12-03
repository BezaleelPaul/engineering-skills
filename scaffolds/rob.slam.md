---
subdomain: rob.slam
division: '11'
division_title: Robotics Engineering
title: SLAM
status: scaffold
prerequisites:
- rob.sensors-estimation
- cs.algorithms
sources:
- name: Probabilistic Robotics (Thrun, Burgard, Fox)
  kind: textbook
- name: ORB-SLAM3 paper and repository
  kind: repository
  url: https://github.com/UZ-SLAMLab/ORB_SLAM3
---

# SLAM (`rob.slam`) — scaffold

This subdomain is mapped but has **no executable skill yet**. This file is a
work order, not a capability claim. It is excluded from the agent catalog and
from verified coverage.

## Competencies (from the taxonomy)

- **L1 Basic** — Explain mapping, localisation and loop closure, and run an off-the-shelf SLAM system on a dataset.
- **L2 Intermediate** — Tune a visual/LiDAR SLAM pipeline, evaluate trajectory error with ATE/RPE, and diagnose tracking loss.
- **L3 Advanced** — Design a SLAM architecture for a sensor suite and environment, and analyse drift, scale and failure modes.
- **L4 Expert** — Contribute SLAM algorithms or datasets that improve accuracy/robustness in published benchmarks.

## Prerequisites

- `rob.sensors-estimation`
- `cs.algorithms`

## Promotion checklist

Replace this scaffold with a real skill, in this order:

1. Create `11-robotics-engineering/<skill-name>/`.
2. Write `SKILL.md` with all 12 sections and `metadata.yaml` with
   `taxonomy_refs: [rob.slam]` and `status: draft`.
3. Ship at least one runnable tool and a test that fails on a plausible mistake.
4. Validate: `python3 00-governance/engineering-skill-standard/tools/validate_skill.py <dir>`.
5. Score: `python3 00-governance/engineering-skill-quality-assurance/tools/score_skill.py <dir>`.
6. Run `python3 scripts/scaffold.py`; this file disappears when the claim lands.

## Sources

- Probabilistic Robotics (Thrun, Burgard, Fox) (textbook)
- ORB-SLAM3 paper and repository (repository) — https://github.com/UZ-SLAMLab/ORB_SLAM3

## Why the scaffold exists

Coverage is measured two ways: *represented* (mapped by the taxonomy) and
*executable* (backed by a validated skill). This file makes the gap explicit
without pretending it is closed.
