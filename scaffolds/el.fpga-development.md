---
subdomain: el.fpga-development
division: '07'
division_title: Electronics Engineering
title: FPGA Development
status: scaffold
prerequisites:
- el.digital-logic
sources:
- name: FPGA Prototyping by Verilog Examples (Chu)
  kind: textbook
- name: AMD/Xilinx Vivado design flows
  kind: documentation
  url: https://docs.amd.com/
---

# FPGA Development (`el.fpga-development`) — scaffold

This subdomain is mapped but has **no executable skill yet**. This file is a
work order, not a capability claim. It is excluded from the agent catalog and
from verified coverage.

## Competencies (from the taxonomy)

- **L1 Basic** — Write synthesizable Verilog/VHDL for combinational and clocked logic, and run synthesis and simulation.
- **L2 Intermediate** — Build a design with constraints, timing analysis, block RAM and a simple interface; close timing at a modest clock.
- **L3 Advanced** — Design pipelined high-throughput datapaths, CDC, DDR interfaces, and verify with constrained-random testbenches.
- **L4 Expert** — Create architectures or tooling that achieve new performance/Watt or productivity results, with reproducible benchmarks.

## Prerequisites

- `el.digital-logic`

## Promotion checklist

Replace this scaffold with a real skill, in this order:

1. Create `07-electronics-engineering/<skill-name>/`.
2. Write `SKILL.md` with all 12 sections and `metadata.yaml` with
   `taxonomy_refs: [el.fpga-development]` and `status: draft`.
3. Ship at least one runnable tool and a test that fails on a plausible mistake.
4. Validate: `python3 00-governance/engineering-skill-standard/tools/validate_skill.py <dir>`.
5. Score: `python3 00-governance/engineering-skill-quality-assurance/tools/score_skill.py <dir>`.
6. Run `python3 scripts/scaffold.py`; this file disappears when the claim lands.

## Sources

- FPGA Prototyping by Verilog Examples (Chu) (textbook)
- AMD/Xilinx Vivado design flows (documentation) — https://docs.amd.com/

## Why the scaffold exists

Coverage is measured two ways: *represented* (mapped by the taxonomy) and
*executable* (backed by a validated skill). This file makes the gap explicit
without pretending it is closed.
