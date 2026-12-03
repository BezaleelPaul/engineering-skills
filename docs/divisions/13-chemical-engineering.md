# 13 — Chemical Engineering

Turning chemistry into production at scale: balances, reaction engineering, transport, separations, process control, safety and scale-up. The central skill is predicting whether a process will still work when it is a thousand times larger and someone else is operating it.

| Subdomain | Level | Competency |
|---|---|---|
| `chem.mass-energy-balances` | L1 Basic | Apply conservation of mass and energy to steady-state unit operations, and convert units and compositions correctly. |
| `chem.mass-energy-balances` | L2 Intermediate | Solve recycle, purge and bypass balances, and build an energy balance with heats of reaction and phase change. |
| `chem.mass-energy-balances` | L3 Advanced | Close balances on an entire process with uncertainty, and use them to diagnose plant data inconsistencies. |
| `chem.mass-energy-balances` | L4 Expert | Develop balance methods or reconciliation techniques adopted in process design or operations. |
| `chem.reaction-engineering` | L1 Basic | Explain reaction rate, order, conversion, selectivity and the difference between batch and continuous reactors. |
| `chem.reaction-engineering` | L2 Intermediate | Size CSTR/PFR reactors from kinetic data, account for heat effects, and test a rate law against experiment. |
| `chem.reaction-engineering` | L3 Advanced | Design for selectivity, catalyst deactivation and non-isothermal stability; model transport-limited reactions. |
| `chem.reaction-engineering` | L4 Expert | Develop kinetic models or reactor designs with measured yield or selectivity improvements. |
| `chem.thermodynamics` | L1 Basic | Explain enthalpy, entropy, Gibbs free energy and phase equilibrium qualitatively, and read a phase diagram. |
| `chem.thermodynamics` | L2 Intermediate | Compute equilibrium compositions and activity coefficients, and use an equation of state within its validity. |
| `chem.thermodynamics` | L3 Advanced | Model non-ideal mixtures, chemical equilibrium at high pressure, and phase behaviour for process design. |
| `chem.thermodynamics` | L4 Expert | Develop thermodynamic models or measurements that improve prediction of real mixtures. |
| `chem.transport-phenomena` | L1 Basic | Explain diffusion, conduction, convection and the analogy between momentum, heat and mass transfer. |
| `chem.transport-phenomena` | L2 Intermediate | Solve 1D transport problems, estimate transfer coefficients, and size a heat exchanger or packed bed. |
| `chem.transport-phenomena` | L3 Advanced | Solve coupled multi-dimensional transport with reaction, and validate against experiment or CFD. |
| `chem.transport-phenomena` | L4 Expert | Develop transport models or correlations adopted for a class of systems, with measured accuracy. |
| `chem.separations` | L1 Basic | Explain distillation, absorption, extraction and drying, and compute a simple stage or theoretical plate count. |
| `chem.separations` | L2 Intermediate | Design a distillation column with McCabe-Thiele or rigorous simulation, and select a separation route for a mixture. |
| `chem.separations` | L3 Advanced | Optimise a separation train for energy and cost, handle azeotropes, and design membrane or adsorption processes. |
| `chem.separations` | L4 Expert | Develop separation schemes or intensification methods with measured energy or purity gains. |
| `chem.process-control` | L1 Basic | Explain feedback, setpoint, error and PID, and tune a loop on a simulated process. |
| `chem.process-control` | L2 Intermediate | Design cascade and feedforward control, identify a process model from step tests, and evaluate loop stability. |
| `chem.process-control` | L3 Advanced | Design plant-wide control and model predictive control, and handle dead time, interaction and constraint handling. |
| `chem.process-control` | L4 Expert | Develop control strategies or identification methods with measured plant performance improvement. |
| `chem.process-safety` | L1 Basic | Identify flammability, toxicity, reactivity and pressure hazards, and explain relief and isolation. |
| `chem.process-safety` | L2 Intermediate | Run a HAZOP on a simple process, size a relief device, and read an MSDS/SDS critically. |
| `chem.process-safety` | L3 Advanced | Lead layer-of-protection analysis, model consequence and frequency, and design inherently safer processes. |
| `chem.process-safety` | L4 Expert | Develop safety methods or incident-analysis techniques accepted by regulators or industry. |
| `chem.scale-up` | L1 Basic | Explain why mixing, heat removal and residence time change with scale, and list the main scale-up risks. |
| `chem.scale-up` | L2 Intermediate | Produce a process flow diagram and mass/energy balance for a pilot unit, and identify critical scale-up parameters. |
| `chem.scale-up` | L3 Advanced | Design a pilot-to-plant scale-up with dimensional analysis and validated mixing/heat-transfer models. |
| `chem.scale-up` | L4 Expert | Deliver a scale-up that meets throughput, purity and safety targets, with published methodology. |

## Prerequisites and sources

### Mass and Energy Balances (`chem.mass-energy-balances`)

- **Prerequisites:** `mech.thermodynamics`
- **Source (textbook):** Elementary Principles of Chemical Processes (Felder, Rousseau)
- **Source (textbook):** Basic Principles and Calculations in Chemical Engineering (Himmelblau)

### Reaction Engineering (`chem.reaction-engineering`)

- **Prerequisites:** `chem.mass-energy-balances`, `chem.thermodynamics`
- **Source (textbook):** Elements of Chemical Reaction Engineering (Fogler)
- **Source (textbook):** Chemical Reactor Analysis and Design (Froment, Bischoff, De Wilde)

### Chemical Thermodynamics (`chem.thermodynamics`)

- **Prerequisites:** `xd.applied-physics`
- **Source (textbook):** Introduction to Chemical Engineering Thermodynamics (Smith, Van Ness, Abbott)
- **Source (textbook):** Molecular Thermodynamics of Fluid-Phase Equilibria (Prausnitz et al.)

### Transport Phenomena (`chem.transport-phenomena`)

- **Prerequisites:** `mech.fluid-mechanics`, `chem.thermodynamics`
- **Source (textbook):** Transport Phenomena (Bird, Stewart, Lightfoot)
- **Source (textbook):** Heat Transfer (Incropera et al.) — chemical process context

### Separation Processes (`chem.separations`)

- **Prerequisites:** `chem.thermodynamics`, `chem.transport-phenomena`
- **Source (textbook):** Separation Process Principles (Seader, Henley, Roper)
- **Source (reference):** Perry's Chemical Engineers' Handbook — distillation

### Process Control (`chem.process-control`)

- **Prerequisites:** `res.statistics`, `sys.linux-administration`
- **Source (textbook):** Process Dynamics and Control (Seborg, Edgar, Mellichamp)
- **Source (textbook):** Chemical Process Control (Stephanopoulos)

### Process Safety (`chem.process-safety`)

- **Prerequisites:** `chem.mass-energy-balances`, `ee.electrical-safety`
- **Source (textbook):** Chemical Process Safety: Fundamentals with Applications (Crowl, Louvar)
- **Source (standard):** IEC 61511 — Functional safety: safety instrumented systems

### Scale-Up and Process Design (`chem.scale-up`)

- **Prerequisites:** `chem.reaction-engineering`, `chem.separations`
- **Source (textbook):** Chemical Engineering Design (Towler, Sinnott)
- **Source (textbook):** Analysis, Synthesis, and Design of Chemical Processes (Turton et al.)
