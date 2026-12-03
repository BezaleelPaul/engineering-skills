# 12 — Aerospace Engineering

Flight and space systems: aerodynamics, propulsion, structures, flight dynamics, guidance and control, avionics, space systems and certification. Mass, safety margins and failure consequences define the discipline.

| Subdomain | Level | Competency |
|---|---|---|
| `aero.aerodynamics` | L1 Basic | Explain lift, drag, boundary layers and the standard atmosphere, and compute lift from a lift coefficient. |
| `aero.aerodynamics` | L2 Intermediate | Analyse airfoils and finite wings, estimate drag polars, and validate with wind-tunnel or CFD data. |
| `aero.aerodynamics` | L3 Advanced | Design for transonic/supersonic regimes, analyse stability derivatives, and judge CFD fidelity against test. |
| `aero.aerodynamics` | L4 Expert | Develop aerodynamic methods or configurations with measured performance gains and validated prediction. |
| `aero.propulsion` | L1 Basic | Explain thrust, specific impulse, bypass ratio and the Brayton cycle for jet and rocket engines. |
| `aero.propulsion` | L2 Intermediate | Compute nozzle and cycle performance, select a propulsion type for a mission, and analyse thrust lapse with altitude. |
| `aero.propulsion` | L3 Advanced | Design a propulsion cycle or test campaign, and analyse stability, cooling and structural limits. |
| `aero.propulsion` | L4 Expert | Develop propulsion concepts or test methods with measured performance or reliability improvements. |
| `aero.structures` | L1 Basic | Compute stress in thin-walled and beam structures, and explain buckling and fatigue in aircraft structures. |
| `aero.structures` | L2 Intermediate | Analyse a wing or fuselage section under load, apply safety factors, and design a lightweight structure. |
| `aero.structures` | L3 Advanced | Design for damage tolerance, flutter and aeroelasticity; run certification-style static and fatigue analyses. |
| `aero.structures` | L4 Expert | Develop structural concepts or analysis methods with validated weight or life improvements. |
| `aero.flight-dynamics` | L1 Basic | Explain the six degrees of freedom, stability axes, and the effect of control surfaces on motion. |
| `aero.flight-dynamics` | L2 Intermediate | Linearise the equations of motion, compute modes (phugoid, short-period, Dutch roll), and simulate a flight condition. |
| `aero.flight-dynamics` | L3 Advanced | Analyse stability across the envelope, handle nonlinear and flexible dynamics, and design handling-quality criteria. |
| `aero.flight-dynamics` | L4 Expert | Develop flight-dynamics models or control concepts validated in flight test. |
| `aero.gnc` | L1 Basic | Explain the guidance/navigation/control split, and implement a PID attitude controller in simulation. |
| `aero.gnc` | L2 Intermediate | Design a navigation solution from IMU/GPS, tune attitude and path-following controllers, and verify in Monte Carlo. |
| `aero.gnc` | L3 Advanced | Design guidance laws and fault-tolerant navigation, analyse robustness to sensor failure and wind, and validate with hardware-in-the-loop. |
| `aero.gnc` | L4 Expert | Develop GNC architectures or algorithms demonstrated in flight or high-fidelity test. |
| `aero.avionics` | L1 Basic | Explain avionics buses (ARINC 429, CAN, Ethernet), redundancy and why determinism matters. |
| `aero.avionics` | L2 Intermediate | Build a flight-computer prototype with sensor acquisition, logging and failsafe behaviour. |
| `aero.avionics` | L3 Advanced | Design redundant, partitioned avionics with timing and fault containment; verify against DO-178C objectives. |
| `aero.avionics` | L4 Expert | Develop avionics platforms or certification evidence accepted by authorities. |
| `aero.space-systems` | L1 Basic | Explain orbital mechanics, delta-v, staging and the space environment (vacuum, radiation, thermal). |
| `aero.space-systems` | L2 Intermediate | Compute a mission delta-v budget, size a propulsion and power system, and analyse a thermal-vacuum requirement. |
| `aero.space-systems` | L3 Advanced | Design a spacecraft subsystem for launch loads and orbital environment; plan AIT and mission assurance. |
| `aero.space-systems` | L4 Expert | Develop mission architectures or technologies with flown or flight-qualified evidence. |
| `aero.certification` | L1 Basic | Explain type certification, continued airworthiness and the role of FAA/EASA/ICAO. |
| `aero.certification` | L2 Intermediate | Map a design to applicable airworthiness requirements and build a compliance matrix. |
| `aero.certification` | L3 Advanced | Plan certification activities, manage means of compliance, and close findings with defensible evidence. |
| `aero.certification` | L4 Expert | Lead certification of a novel configuration or contribute to new airworthiness standards. |

## Prerequisites and sources

### Aerodynamics (`aero.aerodynamics`)

- **Prerequisites:** `mech.fluid-mechanics`
- **Source (textbook):** Fundamentals of Aerodynamics (Anderson)
- **Source (textbook):** Abbott & von Doenhoff, Theory of Wing Sections

### Propulsion (`aero.propulsion`)

- **Prerequisites:** `mech.thermodynamics`, `aero.aerodynamics`
- **Source (textbook):** Elements of Propulsion: Gas Turbines and Rockets (Mattingly)
- **Source (textbook):** Rocket Propulsion Elements (Sutton, Biblarz)

### Aerospace Structures (`aero.structures`)

- **Prerequisites:** `mech.materials-mechanics`, `mech.statics-dynamics`
- **Source (textbook):** Aircraft Structures for Engineering Students (Megginson)
- **Source (reference):** Bruhn, Analysis and Design of Flight Vehicle Structures

### Flight Dynamics (`aero.flight-dynamics`)

- **Prerequisites:** `aero.aerodynamics`, `rob.dynamics-control`
- **Source (textbook):** Flight Stability and Automatic Control (Nelson)
- **Source (textbook):** Dynamics of Flight: Stability and Control (Etkin, Reid)

### Guidance, Navigation and Control (`aero.gnc`)

- **Prerequisites:** `aero.flight-dynamics`, `rob.sensors-estimation`
- **Source (textbook):** Small Unmanned Aircraft: Theory and Practice (Beard, McLain)
- **Source (textbook):** Optimal State Estimation (Simon)

### Avionics and Embedded Systems (`aero.avionics`)

- **Prerequisites:** `el.embedded-c`, `sys.networking`
- **Source (standard):** RTCA DO-178C — Software considerations in airborne systems
- **Source (standard):** ARINC 429 and ARINC 653 specifications

### Space Systems (`aero.space-systems`)

- **Prerequisites:** `aero.propulsion`, `aero.structures`
- **Source (textbook):** Space Mission Analysis and Design (Wertz, Larson)
- **Source (standard):** ECSS standards — space engineering

### Certification and Airworthiness (`aero.certification`)

- **Prerequisites:** `aero.avionics`
- **Source (regulation):** FAA 14 CFR Part 23/25 and EASA CS-23/CS-25
- **Source (standard):** SAE ARP4754A — Development of civil aircraft and systems
