---
subdomain: civ.surveying
division: '14'
division_title: Civil Engineering
title: Surveying and Geomatics
status: scaffold
prerequisites:
- ee.measurement
sources:
- name: 'Surveying: Principles and Applications (Kavanagh)'
  kind: textbook
- name: FGDC Geospatial Positioning Accuracy Standards
  kind: standard
---

# Surveying and Geomatics (`civ.surveying`) — scaffold

This subdomain is mapped but has **no executable skill yet**. This file is a
work order, not a capability claim. It is excluded from the agent catalog and
from verified coverage.

## Competencies (from the taxonomy)

- **L1 Basic** — Use a level and total station to measure distances, angles and elevations, and reduce a traverse.
- **L2 Intermediate** — Establish control, compute coordinates, and produce a topographic survey within a stated accuracy.
- **L3 Advanced** — Design a survey network, and use GNSS/photogrammetry/LiDAR with error analysis and datum control.
- **L4 Expert** — Develop geodetic or remote-sensing methods with validated positional accuracy.

## Prerequisites

- `ee.measurement`

## Promotion checklist

Replace this scaffold with a real skill, in this order:

1. Create `14-civil-engineering/<skill-name>/`.
2. Write `SKILL.md` with all 12 sections and `metadata.yaml` with
   `taxonomy_refs: [civ.surveying]` and `status: draft`.
3. Ship at least one runnable tool and a test that fails on a plausible mistake.
4. Validate: `python3 00-governance/engineering-skill-standard/tools/validate_skill.py <dir>`.
5. Score: `python3 00-governance/engineering-skill-quality-assurance/tools/score_skill.py <dir>`.
6. Run `python3 scripts/scaffold.py`; this file disappears when the claim lands.

## Sources

- Surveying: Principles and Applications (Kavanagh) (textbook)
- FGDC Geospatial Positioning Accuracy Standards (standard)

## Why the scaffold exists

Coverage is measured two ways: *represented* (mapped by the taxonomy) and
*executable* (backed by a validated skill). This file makes the gap explicit
without pretending it is closed.
