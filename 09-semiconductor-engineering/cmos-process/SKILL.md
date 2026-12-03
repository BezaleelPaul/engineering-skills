---
name: cmos-process
description: Reason about how chips are built - lithography resolution and depth of focus, mask count and process flow, dies per wafer and edge loss, with a runnable calculator. Use when a feature size is claimed, when a node change is proposed, or when wafer economics need a number.
origin: Engineering-Intelligence/engineering-skills
---

# 1. Definition and objectives

A CMOS process is a sequence of patterned layers. This skill computes the
resolution the optics allow and the dies a wafer yields before defects, so the
process conversation has numbers.

Taxonomy subdomain: `semi.cmos-process` (prerequisite `semi.device-physics`).

# 2. Prerequisite knowledge

- Photolithography and masks
- Deposition, etch and implantation
- Diffusion and annealing
- Cleanroom practice

# 3. Level classification

| Level | Capability |
|---|---|
| 1 Basic | Name the process steps and a mask layer |
| 2 Intermediate | Resolution, DOF, mask count, dies per wafer |
| 3 Advanced | Integration, strain, advanced patterning, yield learning |
| 4 Expert | New process modules or nodes with measured results |

This skill is written at **level 2**.

# 4. Tools and dependencies

```
tools/process.py    lithography resolution/DOF, gross dies per wafer
tests/test_process.py
```

First-order optics and geometry. Real processes add OPC, multi-patterning, etch
bias and defect-limited yield; the tool bounds the problem.

# 5. Engineering methodology

1. **Start from the feature size** and the wavelength/NA available.
2. **Check the process window**: DOF and overlay, not resolution alone.
3. **Count masks**; each layer is cost and yield risk.
4. **Compute dies per wafer** and edge loss before quoting cost.
5. **Separate gross die from good die**; defects decide the rest.

# 6. Practical implementation procedures

1. Resolution:

   ```sh
   python3 tools/process.py resolution --wavelength 193 --na 0.93
   # resolution 72.6 nm  DOF 111.6 nm
   ```

2. Dies per wafer:

   ```sh
   python3 tools/process.py dies --diameter 300 --die-x 10 --die-y 10 --edge 3
   # gross dies 679
   ```

3. Compare nodes: shorter wavelength or higher NA improves resolution and shrinks
   DOF, which tightens the process window.
4. Multiply masks by layers and check the cost model.
5. Apply the yield model from `semi.yield-reliability` to get good die.
6. Record the node, mask count and assumptions.

**Acceptance:** resolution and DOF computed, mask count and die count stated,
yield model referenced.

**Stop condition:** the required feature is below the resolution at acceptable DOF
— stop and change the node or the design. **Rollback:** keep the previous process
split until the new one is qualified.

# 7. Common mistakes and debugging

| Symptom | Cause | Fix |
|---|---|---|
| Feature prints inconsistently | DOF too small | planarise, adjust focus |
| Yield drops at a new node | defect density | defect reduction, redundancy |
| Cost per die rises | mask count and edge loss | larger die or fewer layers |
| Overlay fails | alignment/thermal | control, design rules |
| Resist profile poor | bake/exposure | process window characterisation |
| Plasma damage | charging | antenna rules, integration |

# 8. Real-world examples

193 nm immersion with NA 0.93 and k1 0.35 resolves about 72.6 nm, with a depth of
focus of 112 nm. The resolution is adequate for the node; the DOF is the hard part,
and it is why planarisation and focus control matter as much as the lens.

A 300 mm wafer with 10 mm dies and 3 mm edge exclusion has about 679 gross die
sites. At 90% yield that is 611 good die; the difference is the defect budget.

# 9. Safety and reliability considerations

- Cleanroom chemicals and gases are hazardous; procedures and PPE are mandatory.
- ESD and contamination control protect both product and people.
- Process changes require qualification, not just a run.
- Environmental controls for emissions and waste are part of the process design.

# 10. Assessment and validation

- `python3 -m unittest discover -s tests` passes.
- Given a node, the learner computes resolution, DOF and die count.
- A test wafer confirms the process window.

# 11. Sources and attribution

- Campbell, *Fabrication Engineering at the Micro- and Nanoscale*.
- Sze & Ng, *Physics of Semiconductor Devices* — process context.
- `semi.device-physics` — the device the process builds.
- `semi.yield-reliability` — good die from gross die.

# 12. Competency requirements for progression

- **L1:** steps and layers.
- **L2:** resolution, DOF, mask and die counts.
- **L3:** integration and advanced patterning.
- **L4:** new modules or nodes with measured results.
