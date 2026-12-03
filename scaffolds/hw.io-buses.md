---
subdomain: hw.io-buses
division: 08
division_title: Computer Hardware
title: I/O Buses and Interconnects
status: scaffold
prerequisites:
- hw.computer-architecture
- el.signal-integrity
sources:
- name: PCI Express Base Specification
  kind: standard
- name: USB 3.2 and USB4 specifications
  kind: standard
---

# I/O Buses and Interconnects (`hw.io-buses`) — scaffold

This subdomain is mapped but has **no executable skill yet**. This file is a
work order, not a capability claim. It is excluded from the agent catalog and
from verified coverage.

## Competencies (from the taxonomy)

- **L1 Basic** — Explain how PCIe, USB, I2C and SPI move data, including lanes, packets, addressing and error handling.
- **L2 Intermediate** — Bring up and debug a device on a bus with a protocol analyser, and implement a driver or firmware endpoint.
- **L3 Advanced** — Design high-bandwidth links with equalisation and signal integrity margins, and analyse protocol-level latency and errors.
- **L4 Expert** — Contribute to interconnect specifications or develop link technology with measured bandwidth/efficiency gains.

## Prerequisites

- `hw.computer-architecture`
- `el.signal-integrity`

## Promotion checklist

Replace this scaffold with a real skill, in this order:

1. Create `08-computer-hardware/<skill-name>/`.
2. Write `SKILL.md` with all 12 sections and `metadata.yaml` with
   `taxonomy_refs: [hw.io-buses]` and `status: draft`.
3. Ship at least one runnable tool and a test that fails on a plausible mistake.
4. Validate: `python3 00-governance/engineering-skill-standard/tools/validate_skill.py <dir>`.
5. Score: `python3 00-governance/engineering-skill-quality-assurance/tools/score_skill.py <dir>`.
6. Run `python3 scripts/scaffold.py`; this file disappears when the claim lands.

## Sources

- PCI Express Base Specification (standard)
- USB 3.2 and USB4 specifications (standard)

## Why the scaffold exists

Coverage is measured two ways: *represented* (mapped by the taxonomy) and
*executable* (backed by a validated skill). This file makes the gap explicit
without pretending it is closed.
