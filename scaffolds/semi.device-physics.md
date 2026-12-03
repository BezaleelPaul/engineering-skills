---
subdomain: semi.device-physics
division: 09
division_title: Semiconductor Engineering
title: Device Physics
status: scaffold
prerequisites:
- xd.applied-physics
- mat.semiconductor-materials
sources:
- name: Physics of Semiconductor Devices (Sze, Ng)
  kind: textbook
- name: Semiconductor Device Fundamentals (Pierret)
  kind: textbook
---

# Device Physics (`semi.device-physics`) — scaffold

This subdomain is mapped but has **no executable skill yet**. This file is a
work order, not a capability claim. It is excluded from the agent catalog and
from verified coverage.

## Competencies (from the taxonomy)

- **L1 Basic** — Explain band structure, doping, p-n junctions, MOS capacitors and threshold voltage qualitatively.
- **L2 Intermediate** — Derive I-V behaviour for diodes and MOSFETs, explain short-channel effects, and relate process parameters to device metrics.
- **L3 Advanced** — Model leakage, variability, reliability and thermal effects; choose device architectures for a target node and application.
- **L4 Expert** — Propose new device concepts or publish measured results that advance a technology node's capability.

## Prerequisites

- `xd.applied-physics`
- `mat.semiconductor-materials`

## Promotion checklist

Replace this scaffold with a real skill, in this order:

1. Create `09-semiconductor-engineering/<skill-name>/`.
2. Write `SKILL.md` with all 12 sections and `metadata.yaml` with
   `taxonomy_refs: [semi.device-physics]` and `status: draft`.
3. Ship at least one runnable tool and a test that fails on a plausible mistake.
4. Validate: `python3 00-governance/engineering-skill-standard/tools/validate_skill.py <dir>`.
5. Score: `python3 00-governance/engineering-skill-quality-assurance/tools/score_skill.py <dir>`.
6. Run `python3 scripts/scaffold.py`; this file disappears when the claim lands.

## Sources

- Physics of Semiconductor Devices (Sze, Ng) (textbook)
- Semiconductor Device Fundamentals (Pierret) (textbook)

## Why the scaffold exists

Coverage is measured two ways: *represented* (mapped by the taxonomy) and
*executable* (backed by a validated skill). This file makes the gap explicit
without pretending it is closed.
