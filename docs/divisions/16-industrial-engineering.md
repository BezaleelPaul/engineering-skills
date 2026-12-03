# 16 — Industrial Engineering

Making systems of people, machines and material efficient and predictable: operations research, lean, production planning, quality, supply chain, automation, human factors and simulation. Improvement must be measured, not asserted.

| Subdomain | Level | Competency |
|---|---|---|
| `ind.operations-research` | L1 Basic | Formulate a linear program, solve it with a tool, and interpret the objective and constraints. |
| `ind.operations-research` | L2 Intermediate | Model scheduling, routing and inventory problems, and validate a solution against a baseline. |
| `ind.operations-research` | L3 Advanced | Use integer, stochastic or multi-objective optimisation, and analyse sensitivity and bounds. |
| `ind.operations-research` | L4 Expert | Develop new models or algorithms with proven solution-quality or speed improvements. |
| `ind.lean-manufacturing` | L1 Basic | Identify the seven wastes, map a value stream, and compute takt time and basic flow metrics. |
| `ind.lean-manufacturing` | L2 Intermediate | Run a kaizen or 5S event, implement pull/kanban, and measure lead-time and WIP reduction. |
| `ind.lean-manufacturing` | L3 Advanced | Design a lean system across a value stream, balance lines, and sustain improvement with standard work. |
| `ind.lean-manufacturing` | L4 Expert | Develop improvement systems or methods with multi-site, measured results. |
| `ind.production-planning` | L1 Basic | Compute demand forecasts, safety stock and reorder points for a single item. |
| `ind.production-planning` | L2 Intermediate | Build an aggregate plan and MRP run, and balance inventory cost against service level. |
| `ind.production-planning` | L3 Advanced | Design multi-echelon inventory and capacity plans under uncertainty, and evaluate trade-offs with simulation. |
| `ind.production-planning` | L4 Expert | Develop planning policies with measured service/cost improvement in a real operation. |
| `ind.quality-engineering` | L1 Basic | Use control charts and histograms, and distinguish common from special-cause variation. |
| `ind.quality-engineering` | L2 Intermediate | Design a sampling plan, run MSA/gauge R&R, and close a corrective action with evidence. |
| `ind.quality-engineering` | L3 Advanced | Apply DOE and six-sigma methods, design tolerances and reliability tests, and lead root-cause analysis. |
| `ind.quality-engineering` | L4 Expert | Develop quality systems or statistical methods with measured defect reduction. |
| `ind.supply-chain` | L1 Basic | Explain procurement, logistics, lead time and the bullwhip effect. |
| `ind.supply-chain` | L2 Intermediate | Design a sourcing and distribution plan, and evaluate supplier risk and total landed cost. |
| `ind.supply-chain` | L3 Advanced | Optimise a network for resilience and cost, model disruption scenarios, and set inventory policy across tiers. |
| `ind.supply-chain` | L4 Expert | Develop supply-chain strategies or models with measured resilience or cost outcomes. |
| `ind.automation` | L1 Basic | Explain PLCs, sensors, actuators and the scan cycle, and read a ladder diagram. |
| `ind.automation` | L2 Intermediate | Program a PLC sequence with interlocks and safety, and commission a sensor/actuator loop. |
| `ind.automation` | L3 Advanced | Design a cell with safety-rated controls, HMI and traceability; integrate robots and conveyors. |
| `ind.automation` | L4 Expert | Develop automation architectures or standards with measured throughput and safety gains. |
| `ind.ergonomics` | L1 Basic | Explain anthropometry, posture, repetition and cognitive load, and identify an obvious ergonomic risk. |
| `ind.ergonomics` | L2 Intermediate | Conduct a task analysis and risk assessment (RULA/REBA), and redesign a workstation to reduce strain. |
| `ind.ergonomics` | L3 Advanced | Design human-machine interfaces and shift systems for safety and performance, validated with users. |
| `ind.ergonomics` | L4 Expert | Develop human-factors methods or standards adopted in an industry. |
| `ind.simulation` | L1 Basic | Explain entities, queues, events and random sampling, and run a simple simulation model. |
| `ind.simulation` | L2 Intermediate | Build and validate a model of a process, run replications, and report confidence intervals. |
| `ind.simulation` | L3 Advanced | Design experiments on a simulation, calibrate to real data, and support a capacity decision. |
| `ind.simulation` | L4 Expert | Develop simulation methods or validation frameworks with measured decision impact. |

## Prerequisites and sources

### Operations Research (`ind.operations-research`)

- **Prerequisites:** `res.statistics`, `cs.algorithms`
- **Source (textbook):** Introduction to Operations Research (Hillier, Lieberman)
- **Source (textbook):** Linear Programming: Foundations and Extensions (Vanderbei)

### Lean and Process Improvement (`ind.lean-manufacturing`)

- **Prerequisites:** none
- **Source (textbook):** Lean Thinking (Womack, Jones)
- **Source (textbook):** Learning to See (Rother, Shook) — value-stream mapping

### Production Planning and Inventory (`ind.production-planning`)

- **Prerequisites:** `ind.operations-research`
- **Source (textbook):** Factory Physics (Hopp, Spearman)
- **Source (standard):** APICS/ASCM CPIM body of knowledge

### Quality Engineering (`ind.quality-engineering`)

- **Prerequisites:** `res.statistics`
- **Source (textbook):** Introduction to Statistical Quality Control (Montgomery)
- **Source (standard):** ISO 9001:2015 — Quality management systems

### Supply Chain Management (`ind.supply-chain`)

- **Prerequisites:** `ind.operations-research`
- **Source (textbook):** Designing and Managing the Supply Chain (Simchi-Levi et al.)
- **Source (textbook):** Supply Chain Management (Chopra, Meindl)

### Industrial Automation (`ind.automation`)

- **Prerequisites:** `el.microcontrollers`, `sys.linux-administration`
- **Source (textbook):** Programmable Logic Controllers (Bolton)
- **Source (standard):** IEC 61131-3 — PLC programming languages

### Ergonomics and Human Factors (`ind.ergonomics`)

- **Prerequisites:** `xd.human-factors`
- **Source (textbook):** Human Factors in Engineering and Design (Sanders, McCormick)
- **Source (standard):** ISO 9241 — Ergonomics of human-system interaction

### Discrete-Event Simulation (`ind.simulation`)

- **Prerequisites:** `res.statistics`, `ind.operations-research`
- **Source (textbook):** Simulation Modeling and Analysis (Law)
- **Source (textbook):** Discrete-Event System Simulation (Banks et al.)
