---
subdomain: sys.virtualization
division: '05'
division_title: Systems Engineering
title: Virtualisation and Emulation
status: scaffold
prerequisites:
- sys.kernel-development
sources:
- name: KVM documentation
  kind: documentation
  url: https://www.linux-kvm.org/page/Documents
- name: QEMU documentation
  kind: documentation
  url: https://www.qemu.org/docs/master/
---

# Virtualisation and Emulation (`sys.virtualization`) — scaffold

This subdomain is mapped but has **no executable skill yet**. This file is a
work order, not a capability claim. It is excluded from the agent catalog and
from verified coverage.

## Competencies (from the taxonomy)

- **L1 Basic** — Explain hypervisors, virtual machines versus containers, and create and manage a VM.
- **L2 Intermediate** — Configure CPU/memory/device passthrough, networking and storage for VMs, and measure isolation overhead.
- **L3 Advanced** — Design virtualisation for performance isolation and live migration, and reason about security boundaries and escape risks.
- **L4 Expert** — Develop new virtualisation mechanisms or significantly improve isolation/performance, with measured evidence.

## Prerequisites

- `sys.kernel-development`

## Promotion checklist

Replace this scaffold with a real skill, in this order:

1. Create `05-systems-engineering/<skill-name>/`.
2. Write `SKILL.md` with all 12 sections and `metadata.yaml` with
   `taxonomy_refs: [sys.virtualization]` and `status: draft`.
3. Ship at least one runnable tool and a test that fails on a plausible mistake.
4. Validate: `python3 00-governance/engineering-skill-standard/tools/validate_skill.py <dir>`.
5. Score: `python3 00-governance/engineering-skill-quality-assurance/tools/score_skill.py <dir>`.
6. Run `python3 scripts/scaffold.py`; this file disappears when the claim lands.

## Sources

- KVM documentation (documentation) — https://www.linux-kvm.org/page/Documents
- QEMU documentation (documentation) — https://www.qemu.org/docs/master/

## Why the scaffold exists

Coverage is measured two ways: *represented* (mapped by the taxonomy) and
*executable* (backed by a validated skill). This file makes the gap explicit
without pretending it is closed.
