---
subdomain: el.microcontrollers
division: '07'
division_title: Electronics Engineering
title: Microcontrollers
status: scaffold
prerequisites:
- el.digital-logic
sources:
- name: Making Embedded Systems (White)
  kind: textbook
- name: STM32 reference manuals
  kind: documentation
  url: https://www.st.com/en/microcontrollers-microprocessors/stm32-32-bit-arm-cortex-mcus.html
---

# Microcontrollers (`el.microcontrollers`) — scaffold

This subdomain is mapped but has **no executable skill yet**. This file is a
work order, not a capability claim. It is excluded from the agent catalog and
from verified coverage.

## Competencies (from the taxonomy)

- **L1 Basic** — Blink an LED, read a button and ADC, and explain GPIO, timers, interrupts and UART on one MCU family.
- **L2 Intermediate** — Build a connected device with I2C/SPI peripherals, DMA, low-power modes and a debuggable firmware layout.
- **L3 Advanced** — Design for real-time determinism, power budgets and fault recovery; debug with a logic analyser and on-target tracing.
- **L4 Expert** — Develop MCU platforms, RTOS ports or silicon-level techniques adopted by other engineers.

## Prerequisites

- `el.digital-logic`

## Promotion checklist

Replace this scaffold with a real skill, in this order:

1. Create `07-electronics-engineering/<skill-name>/`.
2. Write `SKILL.md` with all 12 sections and `metadata.yaml` with
   `taxonomy_refs: [el.microcontrollers]` and `status: draft`.
3. Ship at least one runnable tool and a test that fails on a plausible mistake.
4. Validate: `python3 00-governance/engineering-skill-standard/tools/validate_skill.py <dir>`.
5. Score: `python3 00-governance/engineering-skill-quality-assurance/tools/score_skill.py <dir>`.
6. Run `python3 scripts/scaffold.py`; this file disappears when the claim lands.

## Sources

- Making Embedded Systems (White) (textbook)
- STM32 reference manuals (documentation) — https://www.st.com/en/microcontrollers-microprocessors/stm32-32-bit-arm-cortex-mcus.html

## Why the scaffold exists

Coverage is measured two ways: *represented* (mapped by the taxonomy) and
*executable* (backed by a validated skill). This file makes the gap explicit
without pretending it is closed.
