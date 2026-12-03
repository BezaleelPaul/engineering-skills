---
subdomain: semi.yield-reliability
division: 09
division_title: Semiconductor Engineering
title: Yield and Reliability
status: scaffold
prerequisites:
- semi.cmos-process
- res.statistics
sources:
- name: Reliability of Semiconductor Devices (application notes, JEDEC)
  kind: standard
- name: "JEDEC JESD47 \u2014 stress-test-driven qualification"
  kind: standard
---

# Yield and Reliability (`semi.yield-reliability`) — scaffold

This subdomain is mapped but has **no executable skill yet**. This file is a
work order, not a capability claim. It is excluded from the agent catalog and
from verified coverage.

## Competencies (from the taxonomy)

- **L1 Basic** — Explain defect density, yield models and common failure mechanisms (electromigration, TDDB, HCI).
- **L2 Intermediate** — Analyse yield data, identify systematic vs random failures, and apply burn-in or screening appropriately.
- **L3 Advanced** — Model reliability over lifetime and mission profile, design experiments for failure acceleration, and set qualification plans.
- **L4 Expert** — Develop reliability models or yield-improvement methods adopted in production, with measured ppm impact.

## Prerequisites

- `semi.cmos-process`
- `res.statistics`

## Promotion checklist

Replace this scaffold with a real skill, in this order:

1. Create `09-semiconductor-engineering/<skill-name>/`.
2. Write `SKILL.md` with all 12 sections and `metadata.yaml` with
   `taxonomy_refs: [semi.yield-reliability]` and `status: draft`.
3. Ship at least one runnable tool and a test that fails on a plausible mistake.
4. Validate: `python3 00-governance/engineering-skill-standard/tools/validate_skill.py <dir>`.
5. Score: `python3 00-governance/engineering-skill-quality-assurance/tools/score_skill.py <dir>`.
6. Run `python3 scripts/scaffold.py`; this file disappears when the claim lands.

## Sources

- Reliability of Semiconductor Devices (application notes, JEDEC) (standard)
- JEDEC JESD47 — stress-test-driven qualification (standard)

## Why the scaffold exists

Coverage is measured two ways: *represented* (mapped by the taxonomy) and
*executable* (backed by a validated skill). This file makes the gap explicit
without pretending it is closed.
