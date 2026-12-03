# 09 — Semiconductor Engineering

From device physics to a packaged, tested die: process technology, RTL, verification, physical design, DFT, packaging and yield. The discipline is unforgiving — a mask set is expensive, so correctness must be established before fabrication, not after.

| Subdomain | Level | Competency |
|---|---|---|
| `semi.device-physics` | L1 Basic | Explain band structure, doping, p-n junctions, MOS capacitors and threshold voltage qualitatively. |
| `semi.device-physics` | L2 Intermediate | Derive I-V behaviour for diodes and MOSFETs, explain short-channel effects, and relate process parameters to device metrics. |
| `semi.device-physics` | L3 Advanced | Model leakage, variability, reliability and thermal effects; choose device architectures for a target node and application. |
| `semi.device-physics` | L4 Expert | Propose new device concepts or publish measured results that advance a technology node's capability. |
| `semi.cmos-process` | L1 Basic | Describe the CMOS flow (lithography, etch, deposition, implant, CMP) and explain design rules. |
| `semi.cmos-process` | L2 Intermediate | Read a process design kit, apply layout rules correctly, and explain how a process change affects yield and performance. |
| `semi.cmos-process` | L3 Advanced | Reason about advanced nodes (FinFET/GAA), multi-patterning, strain and interconnect scaling, and evaluate process options. |
| `semi.cmos-process` | L4 Expert | Develop process modules or integration schemes with measured yield or performance impact. |
| `semi.rtl-design` | L1 Basic | Write synthesizable Verilog/SystemVerilog for combinational and sequential logic with a clear module interface. |
| `semi.rtl-design` | L2 Intermediate | Design FSMs, pipelines and bus interfaces; use parameters, resets and clocking conventions that synthesise correctly. |
| `semi.rtl-design` | L3 Advanced | Design for timing, power and area targets, handle CDC and asynchronous interfaces, and write microarchitecture specifications. |
| `semi.rtl-design` | L4 Expert | Create RTL architectures or design methodologies with measured PPA gains and reusable verification evidence. |
| `semi.verification` | L1 Basic | Write directed tests and check expected outputs for a module, and read simulation waveforms. |
| `semi.verification` | L2 Intermediate | Build self-checking testbenches with assertions and coverage; isolate and minimise failing cases. |
| `semi.verification` | L3 Advanced | Plan constrained-random and formal verification, close coverage, and define sign-off criteria with quantified risk. |
| `semi.verification` | L4 Expert | Develop verification methods or formal techniques that find bugs existing flows miss, with measured escape rates. |
| `semi.physical-design` | L1 Basic | Explain floorplanning, placement, clock-tree synthesis and routing, and read a timing report. |
| `semi.physical-design` | L2 Intermediate | Run a small RTL-to-GDS flow, fix setup/hold violations, and check DRC/LVS cleanly. |
| `semi.physical-design` | L3 Advanced | Optimise PPA across corners, handle congestion and IR drop, and make sign-off decisions with margin analysis. |
| `semi.physical-design` | L4 Expert | Develop physical-design methods or tools that improve PPA or turnaround on real blocks. |
| `semi.dft` | L1 Basic | Explain stuck-at faults, scan chains and why test coverage matters for manufacturing. |
| `semi.dft` | L2 Intermediate | Insert and verify scan chains, generate ATPG patterns, and interpret coverage and failure reports. |
| `semi.dft` | L3 Advanced | Plan DFT for a block (scan, compression, MBIST, boundary scan) and balance coverage against area and test time. |
| `semi.dft` | L4 Expert | Develop DFT architectures or diagnosis methods that measurably improve defect screening. |
| `semi.packaging` | L1 Basic | Explain wire bond vs flip-chip, package types, thermal paths and the purpose of underfill. |
| `semi.packaging` | L2 Intermediate | Select a package for power, thermal and signal requirements, and read a package datasheet and footprint. |
| `semi.packaging` | L3 Advanced | Design for thermal cycling, warpage and high-speed signal escape; validate with thermal and mechanical measurement. |
| `semi.packaging` | L4 Expert | Develop packaging or heterogeneous-integration approaches with measured reliability or density gains. |
| `semi.yield-reliability` | L1 Basic | Explain defect density, yield models and common failure mechanisms (electromigration, TDDB, HCI). |
| `semi.yield-reliability` | L2 Intermediate | Analyse yield data, identify systematic vs random failures, and apply burn-in or screening appropriately. |
| `semi.yield-reliability` | L3 Advanced | Model reliability over lifetime and mission profile, design experiments for failure acceleration, and set qualification plans. |
| `semi.yield-reliability` | L4 Expert | Develop reliability models or yield-improvement methods adopted in production, with measured ppm impact. |

## Prerequisites and sources

### Device Physics (`semi.device-physics`)

- **Prerequisites:** `xd.applied-physics`, `mat.semiconductor-materials`
- **Source (textbook):** Physics of Semiconductor Devices (Sze, Ng)
- **Source (textbook):** Semiconductor Device Fundamentals (Pierret)

### CMOS Process Technology (`semi.cmos-process`)

- **Prerequisites:** `semi.device-physics`
- **Source (textbook):** CMOS VLSI Design (Weste, Harris)
- **Source (textbook):** Silicon VLSI Technology (Plummer, Deal, Griffin)

### RTL Design (`semi.rtl-design`)

- **Prerequisites:** `el.digital-logic`
- **Source (textbook):** RTL Modeling with SystemVerilog (Sutherland, Mills)
- **Source (repository):** [OpenROAD — open-source RTL-to-GDS flow](https://github.com/The-OpenROAD-Project/OpenROAD)

### Functional Verification (`semi.verification`)

- **Prerequisites:** `semi.rtl-design`, `el.hardware-verification`
- **Source (textbook):** SystemVerilog for Verification (Spear, Tumbush)
- **Source (standard):** UVM User's Guide (Accellera)

### Physical Design (`semi.physical-design`)

- **Prerequisites:** `semi.cmos-process`, `semi.rtl-design`
- **Source (documentation):** [OpenROAD flow documentation](https://openroad.readthedocs.io/)
- **Source (textbook):** Digital Integrated Circuits (Rabaey, Chandrakasan, Nikolic)

### Design for Test (`semi.dft`)

- **Prerequisites:** `semi.verification`
- **Source (textbook):** Essentials of Electronic Testing (Bushnell, Agrawal)
- **Source (standard):** IEEE 1149.1 (JTAG) and IEEE 1500 standards

### Packaging and Assembly (`semi.packaging`)

- **Prerequisites:** `semi.cmos-process`, `hw.thermal-mechanical`
- **Source (textbook):** Fundamentals of Microsystems Packaging (Tummala)
- **Source (standard):** JEDEC package and reliability standards (JESD22)

### Yield and Reliability (`semi.yield-reliability`)

- **Prerequisites:** `semi.cmos-process`, `res.statistics`
- **Source (standard):** Reliability of Semiconductor Devices (application notes, JEDEC)
- **Source (standard):** JEDEC JESD47 — stress-test-driven qualification
