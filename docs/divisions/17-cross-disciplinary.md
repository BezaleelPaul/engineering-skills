# 17 — Cross-Disciplinary Engineering

Capabilities that no single discipline owns but every real system needs: applied physics, systems thinking, mechatronic integration, engineering economics, technical communication, sustainability and human factors.

| Subdomain | Level | Competency |
|---|---|---|
| `xd.applied-physics` | L1 Basic | Apply mechanics, electromagnetism and thermodynamics at the level needed to reason about a physical design. |
| `xd.applied-physics` | L2 Intermediate | Estimate magnitudes with dimensional analysis, and choose the correct physical model for a design decision. |
| `xd.applied-physics` | L3 Advanced | Derive coupled multi-physics models and identify which approximations dominate the error. |
| `xd.applied-physics` | L4 Expert | Establish new physical models or measurement methods that change engineering practice. |
| `xd.systems-thinking` | L1 Basic | Draw a system boundary, identify inputs/outputs and explain feedback and delay. |
| `xd.systems-thinking` | L2 Intermediate | Map stakeholders, interfaces and failure modes; reason about emergent behaviour and unintended consequences. |
| `xd.systems-thinking` | L3 Advanced | Model system dynamics, trade-offs and lifecycle costs, and design for resilience and evolvability. |
| `xd.systems-thinking` | L4 Expert | Develop systems methods applied to new domains, with documented outcomes. |
| `xd.mechatronics` | L1 Basic | Explain how sensors, actuators, electronics and software close a control loop in a physical device. |
| `xd.mechatronics` | L2 Intermediate | Build an integrated prototype with sensing, actuation, control and a user interface. |
| `xd.mechatronics` | L3 Advanced | Design for real-time constraints, noise, power and fault handling across mechanical/electrical/software boundaries. |
| `xd.mechatronics` | L4 Expert | Develop integrated product architectures with measured performance or reliability gains. |
| `xd.engineering-economics` | L1 Basic | Compute present value, payback and simple ROI for an engineering option. |
| `xd.engineering-economics` | L2 Intermediate | Compare alternatives with NPV/IRR and lifecycle cost, including maintenance and risk. |
| `xd.engineering-economics` | L3 Advanced | Model uncertainty and capital structure, and make a defensible build/buy/defer recommendation. |
| `xd.engineering-economics` | L4 Expert | Develop valuation or portfolio methods with measured decision quality improvement. |
| `xd.technical-writing` | L1 Basic | Write a clear README or procedure with prerequisites, steps and expected output. |
| `xd.technical-writing` | L2 Intermediate | Write a design document or report with a claim, evidence, limitations and reproducible method. |
| `xd.technical-writing` | L3 Advanced | Write specifications and standards that others implement without asking follow-up questions. |
| `xd.technical-writing` | L4 Expert | Produce documentation adopted as a reference by a community or standards body. |
| `xd.sustainability` | L1 Basic | Explain energy, emissions and material flows, and identify the dominant lifecycle impact of a product. |
| `xd.sustainability` | L2 Intermediate | Estimate a carbon/energy footprint with a stated boundary, and compare two design options. |
| `xd.sustainability` | L3 Advanced | Design for circularity, repairability and end-of-life, and quantify trade-offs against performance and cost. |
| `xd.sustainability` | L4 Expert | Develop assessment methods or designs with verified impact reductions. |
| `xd.human-factors` | L1 Basic | Explain perception, workload, error and the difference between a mistake and a slip. |
| `xd.human-factors` | L2 Intermediate | Apply usability heuristics, run a task-based evaluation, and design an interface that prevents misuse. |
| `xd.human-factors` | L3 Advanced | Design safety-critical human-machine interaction and validate with users under realistic load. |
| `xd.human-factors` | L4 Expert | Develop human-factors methods or standards adopted in an industry. |

## Prerequisites and sources

### Applied Physics (`xd.applied-physics`)

- **Prerequisites:** none
- **Source (open-textbook):** [The Feynman Lectures on Physics, Vol. I–II](https://www.feynmanlectures.caltech.edu/)
- **Source (textbook):** University Physics (Young, Freedman)

### Systems Thinking (`xd.systems-thinking`)

- **Prerequisites:** `se.architecture`
- **Source (textbook):** Thinking in Systems (Meadows)
- **Source (standard):** INCOSE Systems Engineering Handbook

### Mechatronic Integration (`xd.mechatronics`)

- **Prerequisites:** `el.microcontrollers`, `rob.dynamics-control`
- **Source (textbook):** Mechatronics: Electronic Control Systems in Mechanical and Electrical Engineering (Bolton)
- **Source (textbook):** Practical Electronics for Inventors (Scherz, Monk)

### Engineering Economics (`xd.engineering-economics`)

- **Prerequisites:** `res.statistics`
- **Source (textbook):** Engineering Economic Analysis (Newnan, Eschenbach, Lavelle)
- **Source (textbook):** Brealey, Myers, Allen, Principles of Corporate Finance

### Technical Communication (`xd.technical-writing`)

- **Prerequisites:** `res.scientific-writing`
- **Source (textbook):** The Elements of Style (Strunk, White)
- **Source (course):** [Google Technical Writing Courses](https://developers.google.com/tech-writing)

### Sustainability and Lifecycle (`xd.sustainability`)

- **Prerequisites:** `xd.systems-thinking`
- **Source (standard):** ISO 14040/14044 — Life cycle assessment
- **Source (textbook):** Cradle to Cradle (McDonough, Braungart)

### Human Factors (`xd.human-factors`)

- **Prerequisites:** `res.statistics`
- **Source (textbook):** The Design of Everyday Things (Norman)
- **Source (standard):** ISO 9241 — Ergonomics of human-system interaction
