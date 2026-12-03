---
subdomain: hw.memory-systems
division: 08
division_title: Computer Hardware
title: Memory Systems
status: scaffold
prerequisites:
- hw.computer-architecture
- ee.circuit-fundamentals
sources:
- name: 'Memory Systems: Cache, DRAM, Disk (Jacobs, Ng, Wang)'
  kind: textbook
- name: JEDEC DDR standards
  kind: standard
---

# Memory Systems (`hw.memory-systems`) — scaffold

This subdomain is mapped but has **no executable skill yet**. This file is a
work order, not a capability claim. It is excluded from the agent catalog and
from verified coverage.

## Competencies (from the taxonomy)

- **L1 Basic** — Explain SRAM, DRAM, cache levels and virtual memory, and compute effective access time.
- **L2 Intermediate** — Design a cache with a replacement policy, measure hit/miss behaviour, and reason about DRAM timing and refresh.
- **L3 Advanced** — Design memory controllers and coherence protocols, and optimise for bandwidth, latency and energy under real traces.
- **L4 Expert** — Develop memory architectures or protocols with measured improvements adopted in silicon or standards.

## Prerequisites

- `hw.computer-architecture`
- `ee.circuit-fundamentals`

## Promotion checklist

Replace this scaffold with a real skill, in this order:

1. Create `08-computer-hardware/<skill-name>/`.
2. Write `SKILL.md` with all 12 sections and `metadata.yaml` with
   `taxonomy_refs: [hw.memory-systems]` and `status: draft`.
3. Ship at least one runnable tool and a test that fails on a plausible mistake.
4. Validate: `python3 00-governance/engineering-skill-standard/tools/validate_skill.py <dir>`.
5. Score: `python3 00-governance/engineering-skill-quality-assurance/tools/score_skill.py <dir>`.
6. Run `python3 scripts/scaffold.py`; this file disappears when the claim lands.

## Sources

- Memory Systems: Cache, DRAM, Disk (Jacobs, Ng, Wang) (textbook)
- JEDEC DDR standards (standard)

## Why the scaffold exists

Coverage is measured two ways: *represented* (mapped by the taxonomy) and
*executable* (backed by a validated skill). This file makes the gap explicit
without pretending it is closed.
