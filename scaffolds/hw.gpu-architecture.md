---
subdomain: hw.gpu-architecture
division: 08
division_title: Computer Hardware
title: GPU and Accelerator Architecture
status: scaffold
prerequisites:
- hw.computer-architecture
- cs.concurrency
sources:
- name: Programming Massively Parallel Processors (Kirk, Hwu)
  kind: textbook
- name: CUDA C Programming Guide
  kind: documentation
  url: https://docs.nvidia.com/cuda/cuda-c-programming-guide/
---

# GPU and Accelerator Architecture (`hw.gpu-architecture`) — scaffold

This subdomain is mapped but has **no executable skill yet**. This file is a
work order, not a capability claim. It is excluded from the agent catalog and
from verified coverage.

## Competencies (from the taxonomy)

- **L1 Basic** — Explain SIMT execution, warps, threads, blocks and the difference between latency and throughput optimisation.
- **L2 Intermediate** — Write a kernel that achieves good occupancy and memory coalescing, and profile it for bottlenecks.
- **L3 Advanced** — Design accelerator datapaths and memory systems, reason about roofline limits, and optimise for a target workload.
- **L4 Expert** — Propose accelerator architectures with measured gains on real workloads and an analysis of generality limits.

## Prerequisites

- `hw.computer-architecture`
- `cs.concurrency`

## Promotion checklist

Replace this scaffold with a real skill, in this order:

1. Create `08-computer-hardware/<skill-name>/`.
2. Write `SKILL.md` with all 12 sections and `metadata.yaml` with
   `taxonomy_refs: [hw.gpu-architecture]` and `status: draft`.
3. Ship at least one runnable tool and a test that fails on a plausible mistake.
4. Validate: `python3 00-governance/engineering-skill-standard/tools/validate_skill.py <dir>`.
5. Score: `python3 00-governance/engineering-skill-quality-assurance/tools/score_skill.py <dir>`.
6. Run `python3 scripts/scaffold.py`; this file disappears when the claim lands.

## Sources

- Programming Massively Parallel Processors (Kirk, Hwu) (textbook)
- CUDA C Programming Guide (documentation) — https://docs.nvidia.com/cuda/cuda-c-programming-guide/

## Why the scaffold exists

Coverage is measured two ways: *represented* (mapped by the taxonomy) and
*executable* (backed by a validated skill). This file makes the gap explicit
without pretending it is closed.
