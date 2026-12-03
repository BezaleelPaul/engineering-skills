# 14 — Civil Engineering

Structures and infrastructure that must stand for decades under loads nobody will supervise: structural analysis and design, geotechnics, materials, hydraulics, transport, construction and surveying. Codes are the floor, not the ceiling.

| Subdomain | Level | Competency |
|---|---|---|
| `civ.structural-analysis` | L1 Basic | Compute reactions and internal forces in determinate beams, trusses and frames using equilibrium. |
| `civ.structural-analysis` | L2 Intermediate | Analyse indeterminate structures with force or stiffness methods, and draw shear/moment diagrams correctly. |
| `civ.structural-analysis` | L3 Advanced | Model three-dimensional structures, account for second-order effects and dynamic loads, and validate against software and hand checks. |
| `civ.structural-analysis` | L4 Expert | Develop analysis methods or validated models for complex structures beyond standard code cases. |
| `civ.structural-design` | L1 Basic | Design a reinforced concrete beam or steel member for bending and shear to a code, and read a design chart. |
| `civ.structural-design` | L2 Intermediate | Design a complete frame element set (slab, beam, column, foundation connection) and check serviceability. |
| `civ.structural-design` | L3 Advanced | Design for seismic, wind and progressive collapse; optimise material use while meeting ductility requirements. |
| `civ.structural-design` | L4 Expert | Develop design approaches or structural systems adopted in practice or standards. |
| `civ.geotechnical` | L1 Basic | Classify soils, read a borehole log, and compute effective stress and basic bearing capacity. |
| `civ.geotechnical` | L2 Intermediate | Design shallow and pile foundations, analyse slope stability and retaining walls, and specify site investigation. |
| `civ.geotechnical` | L3 Advanced | Analyse consolidation settlement, liquefaction and soil-structure interaction, and design ground improvement. |
| `civ.geotechnical` | L4 Expert | Develop geotechnical methods or validated models for difficult ground conditions. |
| `civ.construction-materials` | L1 Basic | Explain concrete mix design, aggregate grading, cement hydration and basic steel properties. |
| `civ.construction-materials` | L2 Intermediate | Design a concrete mix for strength and durability, interpret test results, and specify quality control. |
| `civ.construction-materials` | L3 Advanced | Select materials for aggressive environments, analyse failure and durability, and design for a target service life. |
| `civ.construction-materials` | L4 Expert | Develop material specifications or testing methods that improve durability or sustainability. |
| `civ.hydraulics` | L1 Basic | Apply continuity and energy equations to pipes and open channels, and compute head loss. |
| `civ.hydraulics` | L2 Intermediate | Design a water distribution or drainage system, size pumps and channels, and check flood capacity. |
| `civ.hydraulics` | L3 Advanced | Model unsteady flow and urban drainage, design for storm events, and evaluate resilience. |
| `civ.hydraulics` | L4 Expert | Develop hydraulic models or designs with validated performance under real events. |
| `civ.transportation` | L1 Basic | Explain traffic flow, level of service and geometric design fundamentals for roads. |
| `civ.transportation` | L2 Intermediate | Design an intersection or corridor, analyse capacity with standard methods, and justify the chosen geometry. |
| `civ.transportation` | L3 Advanced | Model demand and network performance, evaluate safety and multimodal trade-offs, and plan for growth. |
| `civ.transportation` | L4 Expert | Develop transport models or policy evaluations with measured mobility or safety outcomes. |
| `civ.construction-management` | L1 Basic | Read a drawing set, produce a bill of quantities, and build a simple schedule with dependencies. |
| `civ.construction-management` | L2 Intermediate | Plan a project with critical-path scheduling, cost control and safety planning, and manage procurement. |
| `civ.construction-management` | L3 Advanced | Manage risk, claims and multi-contractor coordination, and optimise cost/time/quality under constraints. |
| `civ.construction-management` | L4 Expert | Develop delivery methods or management systems with measured schedule and cost improvements. |
| `civ.surveying` | L1 Basic | Use a level and total station to measure distances, angles and elevations, and reduce a traverse. |
| `civ.surveying` | L2 Intermediate | Establish control, compute coordinates, and produce a topographic survey within a stated accuracy. |
| `civ.surveying` | L3 Advanced | Design a survey network, and use GNSS/photogrammetry/LiDAR with error analysis and datum control. |
| `civ.surveying` | L4 Expert | Develop geodetic or remote-sensing methods with validated positional accuracy. |

## Prerequisites and sources

### Structural Analysis (`civ.structural-analysis`)

- **Prerequisites:** `mech.statics-dynamics`
- **Source (textbook):** Structural Analysis (Hibbeler)
- **Source (textbook):** Matrix Analysis of Framed Structures (Weaver, Gere)

### Structural Design (`civ.structural-design`)

- **Prerequisites:** `civ.structural-analysis`, `civ.construction-materials`
- **Source (standard):** ACI 318 — Building Code Requirements for Structural Concrete
- **Source (standard):** AISC Steel Construction Manual

### Geotechnical Engineering (`civ.geotechnical`)

- **Prerequisites:** `civ.structural-analysis`, `mech.fluid-mechanics`
- **Source (textbook):** Principles of Geotechnical Engineering (Das)
- **Source (textbook):** Soil Mechanics and Foundations (Budhu)

### Construction Materials (`civ.construction-materials`)

- **Prerequisites:** `mech.materials-mechanics`
- **Source (textbook):** Concrete: Microstructure, Properties, and Materials (Mehta, Monteiro)
- **Source (standard):** ASTM C31/C39 — concrete sampling and strength testing

### Hydraulics and Water Systems (`civ.hydraulics`)

- **Prerequisites:** `mech.fluid-mechanics`
- **Source (textbook):** Open-Channel Hydraulics (Chow)
- **Source (textbook):** Water Supply and Pollution Control (Viessman, Hammer)

### Transportation Engineering (`civ.transportation`)

- **Prerequisites:** `res.statistics`, `civ.hydraulics`
- **Source (standard):** Highway Capacity Manual (TRB)
- **Source (textbook):** Traffic Engineering (Roess, Prassas, McShane)

### Construction Management (`civ.construction-management`)

- **Prerequisites:** `xd.engineering-economics`
- **Source (textbook):** Construction Project Management (Gould, Joyce)
- **Source (standard):** PMI PMBOK Guide

### Surveying and Geomatics (`civ.surveying`)

- **Prerequisites:** `ee.measurement`
- **Source (textbook):** Surveying: Principles and Applications (Kavanagh)
- **Source (standard):** FGDC Geospatial Positioning Accuracy Standards
