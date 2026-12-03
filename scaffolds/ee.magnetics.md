---
subdomain: ee.magnetics
division: '06'
division_title: Electrical Engineering
title: Magnetics and Transformers
status: scaffold
prerequisites:
- ee.circuit-fundamentals
sources:
- name: "Fundamentals of Power Electronics (Erickson, Maksimovic) \u2014 magnetics"
  kind: textbook
- name: Magnetic Components for Power Electronics (Goldman)
  kind: textbook
---

# Magnetics and Transformers (`ee.magnetics`) — scaffold

This subdomain is mapped but has **no executable skill yet**. This file is a
work order, not a capability claim. It is excluded from the agent catalog and
from verified coverage.

## Competencies (from the taxonomy)

- **L1 Basic** — Explain magnetic flux, inductance, permeability and saturation, and compute an inductor from core geometry.
- **L2 Intermediate** — Design an inductor/transformer for a converter, select core material and wire, and measure core and copper loss.
- **L3 Advanced** — Optimise for loss, size and thermal limits, model parasitics, and design for high-frequency or high-isolation constraints.
- **L4 Expert** — Develop magnetic component designs or materials that set new performance benchmarks.

## Prerequisites

- `ee.circuit-fundamentals`

## Promotion checklist

Replace this scaffold with a real skill, in this order:

1. Create `06-electrical-engineering/<skill-name>/`.
2. Write `SKILL.md` with all 12 sections and `metadata.yaml` with
   `taxonomy_refs: [ee.magnetics]` and `status: draft`.
3. Ship at least one runnable tool and a test that fails on a plausible mistake.
4. Validate: `python3 00-governance/engineering-skill-standard/tools/validate_skill.py <dir>`.
5. Score: `python3 00-governance/engineering-skill-quality-assurance/tools/score_skill.py <dir>`.
6. Run `python3 scripts/scaffold.py`; this file disappears when the claim lands.

## Sources

- Fundamentals of Power Electronics (Erickson, Maksimovic) — magnetics (textbook)
- Magnetic Components for Power Electronics (Goldman) (textbook)

## Why the scaffold exists

Coverage is measured two ways: *represented* (mapped by the taxonomy) and
*executable* (backed by a validated skill). This file makes the gap explicit
without pretending it is closed.
