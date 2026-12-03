---
subdomain: sys.device-drivers
division: '05'
division_title: Systems Engineering
title: Device Drivers and Hardware Interfaces
status: scaffold
prerequisites:
- sys.kernel-development
- el.microcontrollers
sources:
- name: Linux Device Drivers (3rd ed.)
  kind: open-book
  url: https://lwn.net/Kernel/LDD3/
- name: "Linux kernel documentation \u2014 driver API"
  kind: documentation
  url: https://docs.kernel.org/driver-api/
---

# Device Drivers and Hardware Interfaces (`sys.device-drivers`) — scaffold

This subdomain is mapped but has **no executable skill yet**. This file is a
work order, not a capability claim. It is excluded from the agent catalog and
from verified coverage.

## Competencies (from the taxonomy)

- **L1 Basic** — Explain memory-mapped I/O, interrupts and the driver model, and load a simple character driver.
- **L2 Intermediate** — Write a driver for a real peripheral using the correct subsystem (I2C, SPI, USB, PCI), with DMA and error handling.
- **L3 Advanced** — Handle concurrency, hotplug, power management and real-time constraints; diagnose with traces and hardware measurement.
- **L4 Expert** — Author upstream drivers or new subsystem abstractions adopted by maintainers.

## Prerequisites

- `sys.kernel-development`
- `el.microcontrollers`

## Promotion checklist

Replace this scaffold with a real skill, in this order:

1. Create `05-systems-engineering/<skill-name>/`.
2. Write `SKILL.md` with all 12 sections and `metadata.yaml` with
   `taxonomy_refs: [sys.device-drivers]` and `status: draft`.
3. Ship at least one runnable tool and a test that fails on a plausible mistake.
4. Validate: `python3 00-governance/engineering-skill-standard/tools/validate_skill.py <dir>`.
5. Score: `python3 00-governance/engineering-skill-quality-assurance/tools/score_skill.py <dir>`.
6. Run `python3 scripts/scaffold.py`; this file disappears when the claim lands.

## Sources

- Linux Device Drivers (3rd ed.) (open-book) — https://lwn.net/Kernel/LDD3/
- Linux kernel documentation — driver API (documentation) — https://docs.kernel.org/driver-api/

## Why the scaffold exists

Coverage is measured two ways: *represented* (mapped by the taxonomy) and
*executable* (backed by a validated skill). This file makes the gap explicit
without pretending it is closed.
