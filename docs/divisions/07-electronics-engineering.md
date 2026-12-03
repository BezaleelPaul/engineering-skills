# 07 — Electronics Engineering

From logic gate to manufactured board: digital design, microcontrollers, embedded software, PCB layout, FPGAs, signal integrity, EMC and verification. The unit of delivery is a board that works in the real environment, not a schematic that simulates.

| Subdomain | Level | Competency |
|---|---|---|
| `el.digital-logic` | L1 Basic | Convert between number bases, design combinational circuits with truth tables and Karnaugh maps, and explain flip-flops. |
| `el.digital-logic` | L2 Intermediate | Design clocked state machines, handle metastability and reset strategy, and simulate with a testbench. |
| `el.digital-logic` | L3 Advanced | Design for timing closure, pipelining and clock-domain crossing; prove equivalence between RTL and specification. |
| `el.digital-logic` | L4 Expert | Develop new logic families, verification methods or timing techniques with published results. |
| `el.microcontrollers` | L1 Basic | Blink an LED, read a button and ADC, and explain GPIO, timers, interrupts and UART on one MCU family. |
| `el.microcontrollers` | L2 Intermediate | Build a connected device with I2C/SPI peripherals, DMA, low-power modes and a debuggable firmware layout. |
| `el.microcontrollers` | L3 Advanced | Design for real-time determinism, power budgets and fault recovery; debug with a logic analyser and on-target tracing. |
| `el.microcontrollers` | L4 Expert | Develop MCU platforms, RTOS ports or silicon-level techniques adopted by other engineers. |
| `el.embedded-c` | L1 Basic | Write correct C for an MCU using fixed-width types, volatile for MMIO, and interrupt-safe flags. |
| `el.embedded-c` | L2 Intermediate | Structure firmware into drivers, HAL and application layers; manage memory statically and use a build with warnings-as-errors. |
| `el.embedded-c` | L3 Advanced | Write lock-free ISR/main communication, reason about undefined behaviour and optimisation, and use static analysis in CI. |
| `el.embedded-c` | L4 Expert | Contribute language/runtime techniques for constrained systems, or demonstrate formally verified firmware behaviour. |
| `el.pcb-design` | L1 Basic | Create a schematic and two-layer board in KiCad, place decoupling, route power/ground, and generate fabrication outputs. |
| `el.pcb-design` | L2 Intermediate | Design a manufacturable multi-layer board with controlled impedance, proper stackup, DFM/DRC checks and a BOM. |
| `el.pcb-design` | L3 Advanced | Design high-speed or mixed-signal boards with length matching, return-path control, and validated SI/PI simulation. |
| `el.pcb-design` | L4 Expert | Develop board-design methods or reference designs that achieve measured performance beyond typical practice. |
| `el.fpga-development` | L1 Basic | Write synthesizable Verilog/VHDL for combinational and clocked logic, and run synthesis and simulation. |
| `el.fpga-development` | L2 Intermediate | Build a design with constraints, timing analysis, block RAM and a simple interface; close timing at a modest clock. |
| `el.fpga-development` | L3 Advanced | Design pipelined high-throughput datapaths, CDC, DDR interfaces, and verify with constrained-random testbenches. |
| `el.fpga-development` | L4 Expert | Create architectures or tooling that achieve new performance/Watt or productivity results, with reproducible benchmarks. |
| `el.signal-integrity` | L1 Basic | Explain rise time, transmission lines, reflections and why ground return matters. |
| `el.signal-integrity` | L2 Intermediate | Terminate a line correctly, choose stackup and routing for impedance, and measure overshoot/ringing on a scope. |
| `el.signal-integrity` | L3 Advanced | Model and simulate SI/PI (S-parameters, eye diagrams), design for jitter and crosstalk margins, and correlate simulation with measurement. |
| `el.signal-integrity` | L4 Expert | Develop SI/PI methods or models adopted in industry, with validated correlation to hardware. |
| `el.emc` | L1 Basic | Explain radiated/conducted emissions and immunity, and why shielding, filtering and layout affect compliance. |
| `el.emc` | L2 Intermediate | Pre-scan a design, identify an emission source, and apply filtering/shielding with measured improvement. |
| `el.emc` | L3 Advanced | Design to CISPR/FCC limits from the start, plan a compliance campaign, and fix marginal failures without over-design. |
| `el.emc` | L4 Expert | Develop EMC mitigation techniques or measurement methods accepted by certification bodies. |
| `el.hardware-verification` | L1 Basic | Write directed tests for RTL, check outputs against expected vectors, and read a waveform. |
| `el.hardware-verification` | L2 Intermediate | Build a self-checking testbench with coverage, randomisation and assertions; reproduce and minimise failures. |
| `el.hardware-verification` | L3 Advanced | Design constrained-random or formal verification plans, measure coverage closure, and gate tape-out on evidence. |
| `el.hardware-verification` | L4 Expert | Develop verification methodologies or formal techniques that find bugs existing flows miss, with measured escape rates. |

## Prerequisites and sources

### Digital Logic (`el.digital-logic`)

- **Prerequisites:** `ee.circuit-fundamentals`
- **Source (textbook):** Digital Design and Computer Architecture (Harris, Harris)
- **Source (course):** [nand2tetris — From NAND to Tetris](https://www.nand2tetris.org/)

### Microcontrollers (`el.microcontrollers`)

- **Prerequisites:** `el.digital-logic`
- **Source (textbook):** Making Embedded Systems (White)
- **Source (documentation):** [STM32 reference manuals](https://www.st.com/en/microcontrollers-microprocessors/stm32-32-bit-arm-cortex-mcus.html)

### Embedded C and C++ (`el.embedded-c`)

- **Prerequisites:** `el.microcontrollers`, `cs.programming-languages`
- **Source (standard):** MISRA C:2012 — guidelines for safety-critical C
- **Source (textbook):** Embedded C Coding Standard (Barr)

### PCB Design (`el.pcb-design`)

- **Prerequisites:** `ee.circuit-fundamentals`, `el.digital-logic`
- **Source (documentation):** [KiCad documentation](https://docs.kicad.org/)
- **Source (standard):** IPC-2221/2222 — Generic and high-speed board design standards

### FPGA Development (`el.fpga-development`)

- **Prerequisites:** `el.digital-logic`
- **Source (textbook):** FPGA Prototyping by Verilog Examples (Chu)
- **Source (documentation):** [AMD/Xilinx Vivado design flows](https://docs.amd.com/)

### Signal Integrity and Power Integrity (`el.signal-integrity`)

- **Prerequisites:** `el.pcb-design`, `ee.magnetics`
- **Source (textbook):** High-Speed Digital Design (Johnson, Graham)
- **Source (textbook):** Signal and Power Integrity — Simplified (Bogatin)

### EMC and Compliance (`el.emc`)

- **Prerequisites:** `el.signal-integrity`
- **Source (standard):** CISPR 32 / FCC Part 15 — emission limits
- **Source (textbook):** EMC for Product Designers (Williams)

### Hardware Verification (`el.hardware-verification`)

- **Prerequisites:** `el.digital-logic`, `se.testing`
- **Source (textbook):** SystemVerilog for Verification (Spear, Tumbush)
- **Source (textbook):** Writing Testbenches (Bergeron)
