---
subdomain: sys.performance-engineering
division: '05'
division_title: Systems Engineering
title: Performance Engineering
status: scaffold
prerequisites:
- sys.linux-administration
- cs.algorithms
sources:
- name: Systems Performance (Gregg, 2nd ed.)
  kind: textbook
- name: "Brendan Gregg \u2014 performance tools and methodology"
  kind: reference
  url: https://www.brendangregg.com/linuxperf.html
---

# Performance Engineering (`sys.performance-engineering`) — scaffold

This subdomain is mapped but has **no executable skill yet**. This file is a
work order, not a capability claim. It is excluded from the agent catalog and
from verified coverage.

## Competencies (from the taxonomy)

- **L1 Basic** — Measure elapsed time and memory, identify an obvious hotspot, and state a baseline.
- **L2 Intermediate** — Profile CPU, memory and I/O with real tools, form a bottleneck hypothesis, and show a before/after improvement.
- **L3 Advanced** — Model systems with queueing or roofline reasoning, eliminate contention and tail latency, and set performance budgets.
- **L4 Expert** — Create measurement methods or optimisations with reproducible, peer-reviewed impact on real systems.

## Prerequisites

- `sys.linux-administration`
- `cs.algorithms`

## Promotion checklist

Replace this scaffold with a real skill, in this order:

1. Create `05-systems-engineering/<skill-name>/`.
2. Write `SKILL.md` with all 12 sections and `metadata.yaml` with
   `taxonomy_refs: [sys.performance-engineering]` and `status: draft`.
3. Ship at least one runnable tool and a test that fails on a plausible mistake.
4. Validate: `python3 00-governance/engineering-skill-standard/tools/validate_skill.py <dir>`.
5. Score: `python3 00-governance/engineering-skill-quality-assurance/tools/score_skill.py <dir>`.
6. Run `python3 scripts/scaffold.py`; this file disappears when the claim lands.

## Sources

- Systems Performance (Gregg, 2nd ed.) (textbook)
- Brendan Gregg — performance tools and methodology (reference) — https://www.brendangregg.com/linuxperf.html

## Why the scaffold exists

Coverage is measured two ways: *represented* (mapped by the taxonomy) and
*executable* (backed by a validated skill). This file makes the gap explicit
without pretending it is closed.
