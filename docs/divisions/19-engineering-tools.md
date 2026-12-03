# 19 — Engineering Tools

The instruments of the trade: version control, CAD/CAE, simulation, measurement, lab safety and build systems. Tool fluency is not the skill — knowing when a tool's answer is trustworthy is.

| Subdomain | Level | Competency |
|---|---|---|
| `tool.git` | L1 Basic | Initialise a repository, commit coherent changes, branch and merge, and write a message that explains why. |
| `tool.git` | L2 Intermediate | Use rebase, bisect and tags deliberately; review diffs for scope; automate checks in CI. |
| `tool.git` | L3 Advanced | Design branching/release policy for a team, recover safely from history errors, and manage large assets or monorepos. |
| `tool.git` | L4 Expert | Build workflows or tooling adopted across projects with measured integration reliability. |
| `tool.cad-cae` | L1 Basic | Create a parametric part and drawing in a CAD tool, and export STEP/STL for downstream use. |
| `tool.cad-cae` | L2 Intermediate | Build assemblies and run a linear CAE study with realistic constraints, then check mesh convergence. |
| `tool.cad-cae` | L3 Advanced | Automate CAD/CAE workflows with scripts, manage configurations, and validate simulation against test. |
| `tool.cad-cae` | L4 Expert | Develop CAD/CAE automation or validation methods adopted by a team. |
| `tool.simulation` | L1 Basic | Run a simulation with stated inputs and boundary conditions, and recognise that output is a model, not truth. |
| `tool.simulation` | L2 Intermediate | Validate a model against an analytical case or experiment, and report convergence and uncertainty. |
| `tool.simulation` | L3 Advanced | Design a simulation campaign, automate parameter sweeps, and quantify model-form and numerical error. |
| `tool.simulation` | L4 Expert | Develop simulation methodology or verification standards adopted in a domain. |
| `tool.measurement` | L1 Basic | Use a DMM, scope, calipers and a scale correctly, record units, and repeat a measurement. |
| `tool.measurement` | L2 Intermediate | Design a measurement plan with calibration, uncertainty and sampling rate appropriate to the phenomenon. |
| `tool.measurement` | L3 Advanced | Build automated data acquisition with correct grounding, filtering and time synchronisation. |
| `tool.measurement` | L4 Expert | Develop measurement systems or calibration standards adopted by others. |
| `tool.lab-safety` | L1 Basic | Identify electrical, chemical, mechanical and laser hazards, and use PPE and an emergency stop correctly. |
| `tool.lab-safety` | L2 Intermediate | Write and follow a risk assessment and safe operating procedure for a real setup. |
| `tool.lab-safety` | L3 Advanced | Design a safe lab layout and energy-isolation scheme, and lead incident investigation. |
| `tool.lab-safety` | L4 Expert | Set safety standards or training programs with audited compliance. |
| `tool.build-systems` | L1 Basic | Use a package manager and a build tool to install, build and run a project reproducibly. |
| `tool.build-systems` | L2 Intermediate | Write a reproducible build with pinned dependencies and a lockfile, and cache it in CI. |
| `tool.build-systems` | L3 Advanced | Design hermetic, cross-platform builds and dependency policies; diagnose supply-chain and toolchain issues. |
| `tool.build-systems` | L4 Expert | Develop build systems or reproducible-build methods adopted across projects. |

## Prerequisites and sources

### Version Control Practice (`tool.git`)

- **Prerequisites:** `se.version-control`
- **Source (open-book):** [Pro Git (Chacon, Straub)](https://git-scm.com/book/en/v2)
- **Source (documentation):** [Git documentation](https://git-scm.com/docs)

### CAD/CAE Practice (`tool.cad-cae`)

- **Prerequisites:** `mech.cad`
- **Source (documentation):** [FreeCAD documentation](https://wiki.freecad.org/)
- **Source (documentation):** [CalculiX/PrePoMax documentation](https://www.preponmax.com/)

### Simulation Practice (`tool.simulation`)

- **Prerequisites:** `res.statistics`
- **Source (textbook):** Verification and Validation in Computational Science (Roache)
- **Source (standard):** ASME V&V 10/20 — verification and validation standards

### Measurement Instrumentation (`tool.measurement`)

- **Prerequisites:** `ee.measurement`
- **Source (standard):** NIST Guide to the Expression of Uncertainty in Measurement (GUM)
- **Source (standard):** Measurement Systems Analysis (AIAG MSA, 4th ed.)

### Laboratory and Workshop Safety (`tool.lab-safety`)

- **Prerequisites:** `ee.electrical-safety`
- **Source (regulation):** OSHA Laboratory Standard (29 CFR 1910.1450)
- **Source (standard):** IEC 61010-1 — Safety requirements for electrical equipment

### Build and Dependency Systems (`tool.build-systems`)

- **Prerequisites:** `sys.linux-administration`
- **Source (documentation):** [Reproducible Builds project](https://reproducible-builds.org/docs/)
- **Source (documentation):** [Bazel documentation](https://bazel.build/docs)
