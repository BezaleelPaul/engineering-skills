---
subdomain: sys.kernel-development
division: '05'
division_title: Systems Engineering
title: Kernel Development
status: scaffold
prerequisites:
- sys.linux-administration
sources:
- name: Linux Device Drivers (3rd ed., Corbet, Rubini, Kroah-Hartman)
  kind: open-book
  url: https://lwn.net/Kernel/LDD3/
- name: "Linux kernel documentation \u2014 development process"
  kind: documentation
  url: https://docs.kernel.org/process/development-process.html
---

# Kernel Development (`sys.kernel-development`) — scaffold

This subdomain is mapped but has **no executable skill yet**. This file is a
work order, not a capability claim. It is excluded from the agent catalog and
from verified coverage.

## Competencies (from the taxonomy)

- **L1 Basic** — Explain user vs kernel space, system calls, modules and the scheduler, and build the kernel from source.
- **L2 Intermediate** — Write and load a kernel module, use kernel APIs safely, and debug with dmesg, ftrace and dynamic debug.
- **L3 Advanced** — Modify scheduler, memory or filesystem paths with correctness and performance evidence; handle locking, RCU and preemption.
- **L4 Expert** — Land accepted upstream changes or publish kernel-level research that changes subsystem behaviour.

## Prerequisites

- `sys.linux-administration`

## Promotion checklist

Replace this scaffold with a real skill, in this order:

1. Create `05-systems-engineering/<skill-name>/`.
2. Write `SKILL.md` with all 12 sections and `metadata.yaml` with
   `taxonomy_refs: [sys.kernel-development]` and `status: draft`.
3. Ship at least one runnable tool and a test that fails on a plausible mistake.
4. Validate: `python3 00-governance/engineering-skill-standard/tools/validate_skill.py <dir>`.
5. Score: `python3 00-governance/engineering-skill-quality-assurance/tools/score_skill.py <dir>`.
6. Run `python3 scripts/scaffold.py`; this file disappears when the claim lands.

## Sources

- Linux Device Drivers (3rd ed., Corbet, Rubini, Kroah-Hartman) (open-book) — https://lwn.net/Kernel/LDD3/
- Linux kernel documentation — development process (documentation) — https://docs.kernel.org/process/development-process.html

## Why the scaffold exists

Coverage is measured two ways: *represented* (mapped by the taxonomy) and
*executable* (backed by a validated skill). This file makes the gap explicit
without pretending it is closed.
