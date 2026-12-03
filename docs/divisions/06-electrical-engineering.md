# 06 — Electrical Engineering

Charge, voltage and current as engineering quantities: circuit analysis, analog design, power conversion, magnetics, machines and measurement. Safety is not a section here, it is a constraint on every procedure.

| Subdomain | Level | Competency |
|---|---|---|
| `ee.circuit-fundamentals` | L1 Basic | Apply Ohm's law, Kirchhoff's laws and power formulas; analyse series/parallel resistive circuits and RC/RL transients. |
| `ee.circuit-fundamentals` | L2 Intermediate | Analyse AC circuits with phasors and impedance, use Thevenin/Norton equivalents, and verify a design with a simulator and a breadboard. |
| `ee.circuit-fundamentals` | L3 Advanced | Design for tolerance, temperature, noise and stability; reason about feedback and non-ideal components. |
| `ee.circuit-fundamentals` | L4 Expert | Develop new analysis or design techniques, or establish limits of a circuit topology with rigorous proof and measurement. |
| `ee.analog-electronics` | L1 Basic | Bias a diode, BJT and MOSFET, and explain operating regions, gain and the purpose of decoupling. |
| `ee.analog-electronics` | L2 Intermediate | Design and build single/multi-stage amplifiers and filters to a specification, and measure gain, bandwidth and distortion. |
| `ee.analog-electronics` | L3 Advanced | Design low-noise, low-power or high-speed analog blocks, and analyse stability, offset, PSRR and thermal effects. |
| `ee.analog-electronics` | L4 Expert | Create analog topologies or design methods with measured performance beyond published state of the art. |
| `ee.power-electronics` | L1 Basic | Explain switching converters (buck, boost), duty cycle, ripple and the role of inductors and capacitors. |
| `ee.power-electronics` | L2 Intermediate | Design and test a DC-DC converter or inverter stage, select switches and magnetics, and measure efficiency and thermal rise. |
| `ee.power-electronics` | L3 Advanced | Design for EMC, transient response, isolation and fault tolerance; model losses and validate with measurement. |
| `ee.power-electronics` | L4 Expert | Develop converter topologies or control methods with peer-reviewed efficiency or density gains. |
| `ee.magnetics` | L1 Basic | Explain magnetic flux, inductance, permeability and saturation, and compute an inductor from core geometry. |
| `ee.magnetics` | L2 Intermediate | Design an inductor/transformer for a converter, select core material and wire, and measure core and copper loss. |
| `ee.magnetics` | L3 Advanced | Optimise for loss, size and thermal limits, model parasitics, and design for high-frequency or high-isolation constraints. |
| `ee.magnetics` | L4 Expert | Develop magnetic component designs or materials that set new performance benchmarks. |
| `ee.electric-machines` | L1 Basic | Explain how DC and induction motors produce torque, and read a motor datasheet (torque, current, speed). |
| `ee.electric-machines` | L2 Intermediate | Select a motor and drive for a load, implement basic speed/current control, and measure torque-speed behaviour. |
| `ee.electric-machines` | L3 Advanced | Design field-oriented control, model losses and thermal limits, and tune a drive for efficiency and dynamic response. |
| `ee.electric-machines` | L4 Expert | Contribute new machine designs or control strategies with measured efficiency or power-density improvements. |
| `ee.measurement` | L1 Basic | Use a multimeter, oscilloscope and power supply correctly, and record a measurement with units and uncertainty. |
| `ee.measurement` | L2 Intermediate | Design a measurement setup with correct probing, grounding and filtering; quantify noise, offset and bandwidth limits. |
| `ee.measurement` | L3 Advanced | Design sensor conditioning and calibration chains, and validate against a reference standard with an uncertainty budget. |
| `ee.measurement` | L4 Expert | Develop instrumentation or metrology methods adopted as a reference by others. |
| `ee.electrical-safety` | L1 Basic | Identify shock, arc-flash and thermal hazards, and explain earthing, fuses, isolation and lock-out/tag-out. |
| `ee.electrical-safety` | L2 Intermediate | Work safely on low-voltage systems, select protective devices, and follow a documented energised-work procedure. |
| `ee.electrical-safety` | L3 Advanced | Perform arc-flash and fault-current analysis, design protective coordination, and audit a facility against a standard. |
| `ee.electrical-safety` | L4 Expert | Contribute to safety standards or forensic methods, and demonstrate reduced incident risk with evidence. |

## Prerequisites and sources

### Circuit Fundamentals (`ee.circuit-fundamentals`)

- **Prerequisites:** `xd.applied-physics`
- **Source (textbook):** The Art of Electronics (Horowitz, Hill, 3rd ed.)
- **Source (course):** MIT OCW 6.002 Circuits and Electronics

### Analog Electronics (`ee.analog-electronics`)

- **Prerequisites:** `ee.circuit-fundamentals`
- **Source (textbook):** Microelectronic Circuits (Sedra, Smith)
- **Source (textbook):** Analog Integrated Circuit Design (Carusone, Johns, Martin)

### Power Electronics (`ee.power-electronics`)

- **Prerequisites:** `ee.analog-electronics`, `ee.magnetics`
- **Source (textbook):** Fundamentals of Power Electronics (Erickson, Maksimovic)
- **Source (reference):** [TI Power Supply Design resources](https://www.ti.com/power-management/overview.html)

### Magnetics and Transformers (`ee.magnetics`)

- **Prerequisites:** `ee.circuit-fundamentals`
- **Source (textbook):** Fundamentals of Power Electronics (Erickson, Maksimovic) — magnetics
- **Source (textbook):** Magnetic Components for Power Electronics (Goldman)

### Electric Machines and Drives (`ee.electric-machines`)

- **Prerequisites:** `ee.magnetics`, `ee.power-electronics`
- **Source (textbook):** Electric Machinery (Fitzgerald, Kingsley, Umans)
- **Source (textbook):** Modern Power Electronics and AC Drives (Bose)

### Measurement and Instrumentation (`ee.measurement`)

- **Prerequisites:** `ee.circuit-fundamentals`
- **Source (textbook):** The Art of Electronics (Horowitz, Hill) — measurement chapters
- **Source (standard):** NIST calibration and uncertainty guidance (GUM)

### Electrical Safety (`ee.electrical-safety`)

- **Prerequisites:** `ee.circuit-fundamentals`, `ee.power-electronics`
- **Source (standard):** NFPA 70E — Standard for Electrical Safety in the Workplace
- **Source (standard):** IEEE 1584 — Guide for Performing Arc-Flash Hazard Calculations
