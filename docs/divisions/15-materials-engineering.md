# 15 — Materials Engineering

Why things break, conduct, corrode or hold their shape: structure from the atomic to the macroscopic, phase behaviour, mechanical properties, and the families — metals, polymers, ceramics and semiconductors — plus the characterisation that proves a claim.

| Subdomain | Level | Competency |
|---|---|---|
| `mat.crystal-structure` | L1 Basic | Describe atomic bonding, crystal lattices, Miller indices and the difference between crystalline and amorphous materials. |
| `mat.crystal-structure` | L2 Intermediate | Relate crystal structure and defects (vacancies, dislocations, grain boundaries) to observed properties. |
| `mat.crystal-structure` | L3 Advanced | Analyse texture, defects and interfaces, and predict how processing changes structure and behaviour. |
| `mat.crystal-structure` | L4 Expert | Establish new structure-property relationships with experimental evidence. |
| `mat.phase-thermodynamics` | L1 Basic | Read binary phase diagrams, identify phases and apply the lever rule. |
| `mat.phase-thermodynamics` | L2 Intermediate | Interpret TTT/CCT diagrams, predict microstructures from cooling paths, and compute driving forces for transformation. |
| `mat.phase-thermodynamics` | L3 Advanced | Model multicomponent equilibria, diffusion-controlled transformations and precipitation kinetics. |
| `mat.phase-thermodynamics` | L4 Expert | Develop thermodynamic/kinetic models or new alloy design rules validated by experiment. |
| `mat.mechanical-behavior` | L1 Basic | Explain stress, strain, elastic modulus, yield, ultimate strength and hardness, and read a tensile test. |
| `mat.mechanical-behavior` | L2 Intermediate | Analyse fatigue, creep and fracture data, apply fracture mechanics, and select a material for a load case. |
| `mat.mechanical-behavior` | L3 Advanced | Design against fatigue and fracture with damage tolerance, and relate microstructure to toughening mechanisms. |
| `mat.mechanical-behavior` | L4 Expert | Develop failure-prediction models or new toughening strategies with validated test data. |
| `mat.metals-alloys` | L1 Basic | Identify common steels, aluminium and copper alloys and their typical properties and applications. |
| `mat.metals-alloys` | L2 Intermediate | Select and heat-treat an alloy for a property target, and explain strengthening mechanisms. |
| `mat.metals-alloys` | L3 Advanced | Design alloys or processing routes for strength, corrosion or high-temperature service, and qualify them. |
| `mat.metals-alloys` | L4 Expert | Develop new alloys or processing methods adopted in production, with measured property gains. |
| `mat.polymers` | L1 Basic | Distinguish thermoplastics, thermosets and elastomers, and explain molecular weight, Tg and crystallinity. |
| `mat.polymers` | L2 Intermediate | Select a polymer or composite for a application, and relate processing to anisotropy and properties. |
| `mat.polymers` | L3 Advanced | Design for viscoelasticity, ageing and fibre-matrix failure; model composite strength and durability. |
| `mat.polymers` | L4 Expert | Develop polymer/composite systems or recycling methods with validated performance. |
| `mat.ceramics` | L1 Basic | Explain ionic/covalent bonding in ceramics, brittle behaviour and the role of porosity. |
| `mat.ceramics` | L2 Intermediate | Select a ceramic for thermal, dielectric or wear duty, and interpret strength statistics (Weibull). |
| `mat.ceramics` | L3 Advanced | Design for flaw tolerance and thermal shock, and process ceramics with controlled microstructure. |
| `mat.ceramics` | L4 Expert | Develop ceramic compositions or processing with measured reliability or performance gains. |
| `mat.semiconductor-materials` | L1 Basic | Explain silicon crystal growth, doping, carrier concentration and why purity matters. |
| `mat.semiconductor-materials` | L2 Intermediate | Relate wafer specification, epitaxy and defects to device yield, and interpret resistivity/Hall measurements. |
| `mat.semiconductor-materials` | L3 Advanced | Analyse compound semiconductors, strain engineering and defect control for advanced devices. |
| `mat.semiconductor-materials` | L4 Expert | Develop materials or processes that improve device performance or yield, with measured evidence. |
| `mat.characterization` | L1 Basic | Explain what optical microscopy, SEM, XRD and DSC measure, and prepare a sample correctly. |
| `mat.characterization` | L2 Intermediate | Select a technique for a question, acquire interpretable data, and quantify uncertainty. |
| `mat.characterization` | L3 Advanced | Combine complementary techniques, analyse spectra/diffraction quantitatively, and design a characterisation plan. |
| `mat.characterization` | L4 Expert | Develop characterisation methods or standards adopted by the community. |

## Prerequisites and sources

### Structure and Bonding (`mat.crystal-structure`)

- **Prerequisites:** `xd.applied-physics`
- **Source (textbook):** Materials Science and Engineering: An Introduction (Callister, Rethwisch)
- **Source (textbook):** Introduction to Materials Science for Engineers (Shackelford)

### Phase Equilibria and Transformations (`mat.phase-thermodynamics`)

- **Prerequisites:** `mat.crystal-structure`, `chem.thermodynamics`
- **Source (textbook):** Phase Transformations in Metals and Alloys (Porter, Easterling, Sherif)
- **Source (textbook):** Thermodynamics of Materials (Gaskell)

### Mechanical Behaviour (`mat.mechanical-behavior`)

- **Prerequisites:** `mat.phase-thermodynamics`
- **Source (textbook):** Mechanical Behavior of Materials (Courtney)
- **Source (textbook):** Deformation and Fracture Mechanics of Engineering Materials (Hertzberg)

### Metals and Alloys (`mat.metals-alloys`)

- **Prerequisites:** `mat.phase-thermodynamics`, `mat.mechanical-behavior`
- **Source (reference):** ASM Metals Handbook — Properties and Selection
- **Source (textbook):** Physical Metallurgy Principles (Reed-Hill, Abbaschian)

### Polymers and Composites (`mat.polymers`)

- **Prerequisites:** `mat.phase-thermodynamics`
- **Source (textbook):** Polymer Science and Technology (Fried)
- **Source (textbook):** Mechanics of Composite Materials (Jones)

### Ceramics and Glasses (`mat.ceramics`)

- **Prerequisites:** `mat.phase-thermodynamics`
- **Source (textbook):** Introduction to Ceramics (Kingery, Bowen, Uhlmann)
- **Source (textbook):** Ceramic Processing and Sintering (Rahaman)

### Semiconductor Materials (`mat.semiconductor-materials`)

- **Prerequisites:** `mat.crystal-structure`
- **Source (textbook):** Semiconductor Material and Device Characterization (Schroder)
- **Source (textbook):** Silicon VLSI Technology (Plummer, Deal, Griffin)

### Materials Characterisation (`mat.characterization`)

- **Prerequisites:** `mat.crystal-structure`, `res.statistics`
- **Source (textbook):** Materials Characterization: Introduction to Microscopic and Spectroscopic Methods (Leng)
- **Source (textbook):** Elements of X-ray Diffraction (Cullity, Stock)
