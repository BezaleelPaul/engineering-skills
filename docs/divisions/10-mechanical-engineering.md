# 10 — Mechanical Engineering

Force, motion, heat and fluids turned into machines that hold together: statics and dynamics, materials behaviour, thermodynamics, fluid mechanics, machine elements, CAD, manufacturing and simulation. Calculations must close against measurement, not just against a model.

| Subdomain | Level | Competency |
|---|---|---|
| `mech.statics-dynamics` | L1 Basic | Draw free-body diagrams, solve equilibrium problems, and compute motion under constant acceleration. |
| `mech.statics-dynamics` | L2 Intermediate | Analyse multi-body systems, trusses and frames, and solve dynamics problems with energy and momentum methods. |
| `mech.statics-dynamics` | L3 Advanced | Model vibrations, damping and transient loads; derive equations of motion for coupled systems. |
| `mech.statics-dynamics` | L4 Expert | Develop new analytical or experimental methods in mechanics, validated against physical measurement. |
| `mech.materials-mechanics` | L1 Basic | Compute stress, strain and elastic deformation under axial, bending and torsional loads, and read a stress-strain curve. |
| `mech.materials-mechanics` | L2 Intermediate | Apply failure theories, analyse combined loading, and select a material and safety factor for a real part. |
| `mech.materials-mechanics` | L3 Advanced | Analyse fatigue, creep, buckling and fracture; design for a target life with quantified uncertainty. |
| `mech.materials-mechanics` | L4 Expert | Develop constitutive models or validated design methods for new materials or extreme conditions. |
| `mech.thermodynamics` | L1 Basic | Apply the first law to closed and open systems, and compute conduction, convection and radiation heat rates. |
| `mech.thermodynamics` | L2 Intermediate | Analyse cycles (Rankine, Brayton, refrigeration), size heat exchangers, and compute thermal resistance networks. |
| `mech.thermodynamics` | L3 Advanced | Model transient and coupled heat transfer, evaluate exergy and efficiency limits, and design for thermal management. |
| `mech.thermodynamics` | L4 Expert | Develop thermodynamic models or heat-transfer techniques with measured performance improvements. |
| `mech.fluid-mechanics` | L1 Basic | Apply continuity and Bernoulli, compute Reynolds number, and distinguish laminar from turbulent flow. |
| `mech.fluid-mechanics` | L2 Intermediate | Design pipe networks and pumps, estimate losses, and measure flow rate and pressure drop. |
| `mech.fluid-mechanics` | L3 Advanced | Analyse boundary layers, compressible flow and CFD results critically; validate against experiment. |
| `mech.fluid-mechanics` | L4 Expert | Develop flow models, devices or measurement techniques with peer-reviewed validation. |
| `mech.machine-design` | L1 Basic | Select bearings, shafts and fasteners for a load, and explain fits, tolerances and standard parts. |
| `mech.machine-design` | L2 Intermediate | Design a gearbox, linkage or frame to a specification, check strength and deflection, and produce a drawing set. |
| `mech.machine-design` | L3 Advanced | Design for fatigue, wear, vibration and manufacturability; run tolerance stack-ups and failure-mode analysis. |
| `mech.machine-design` | L4 Expert | Create machine elements or design methodologies with measured reliability or efficiency gains. |
| `mech.cad` | L1 Basic | Model a part and assembly with correct dimensions, and export a manufacturable drawing. |
| `mech.cad` | L2 Intermediate | Produce parametric models, assemblies with mates, and drawings with GD&T that a shop can build from. |
| `mech.cad` | L3 Advanced | Design complex assemblies with tolerance analysis, design-for-manufacture rules and configuration control. |
| `mech.cad` | L4 Expert | Develop CAD methodologies or automation that measurably reduce design time and errors. |
| `mech.manufacturing` | L1 Basic | Explain machining, casting, molding, sheet metal and additive processes, and their tolerances and cost drivers. |
| `mech.manufacturing` | L2 Intermediate | Choose a process for a part, design for it, and specify inspection criteria that match the process capability. |
| `mech.manufacturing` | L3 Advanced | Design for production volume, tooling and assembly; analyse cost, cycle time and defect modes. |
| `mech.manufacturing` | L4 Expert | Develop manufacturing processes or DFM methods with measured yield, cost or lead-time improvements. |
| `mech.fea` | L1 Basic | Explain discretisation, elements, boundary conditions and mesh convergence at a conceptual level. |
| `mech.fea` | L2 Intermediate | Build a linear static model, apply realistic loads and constraints, check convergence, and validate against a hand calculation. |
| `mech.fea` | L3 Advanced | Run nonlinear, modal or transient analyses, judge model error, and correlate simulation with physical test. |
| `mech.fea` | L4 Expert | Develop FE methods or material models adopted beyond a single project, with validation evidence. |

## Prerequisites and sources

### Statics and Dynamics (`mech.statics-dynamics`)

- **Prerequisites:** `xd.applied-physics`
- **Source (textbook):** Engineering Mechanics: Statics and Dynamics (Hibbeler)
- **Source (course):** MIT OCW 8.01 Classical Mechanics

### Mechanics of Materials (`mech.materials-mechanics`)

- **Prerequisites:** `mech.statics-dynamics`, `mat.mechanical-behavior`
- **Source (textbook):** Mechanics of Materials (Hibbeler)
- **Source (textbook):** Shigley's Mechanical Engineering Design

### Thermodynamics and Heat Transfer (`mech.thermodynamics`)

- **Prerequisites:** `xd.applied-physics`
- **Source (textbook):** Fundamentals of Engineering Thermodynamics (Moran, Shapiro)
- **Source (textbook):** Fundamentals of Heat and Mass Transfer (Incropera et al.)

### Fluid Mechanics (`mech.fluid-mechanics`)

- **Prerequisites:** `mech.thermodynamics`, `mech.statics-dynamics`
- **Source (textbook):** Fluid Mechanics (White)
- **Source (textbook):** Boundary Layer Theory (Schlichting)

### Machine Design (`mech.machine-design`)

- **Prerequisites:** `mech.materials-mechanics`, `mech.statics-dynamics`
- **Source (textbook):** Shigley's Mechanical Engineering Design
- **Source (textbook):** Machine Design: An Integrated Approach (Norton)

### CAD and Technical Drawing (`mech.cad`)

- **Prerequisites:** `mech.statics-dynamics`
- **Source (standard):** ASME Y14.5 — Dimensioning and Tolerancing
- **Source (documentation):** [FreeCAD documentation](https://wiki.freecad.org/)

### Manufacturing Processes (`mech.manufacturing`)

- **Prerequisites:** `mech.cad`, `mech.materials-mechanics`
- **Source (textbook):** Manufacturing Engineering and Technology (Kalpakjian, Schmid)
- **Source (reference):** ASM Handbook — Volume 16: Machining

### Finite Element Analysis (`mech.fea`)

- **Prerequisites:** `mech.materials-mechanics`, `mech.statics-dynamics`
- **Source (textbook):** A First Course in Finite Elements (Fish, Belytschko)
- **Source (documentation):** [NASTRAN/CalculiX user documentation](https://www.dhondt.de/ccx_d02.pdf)
