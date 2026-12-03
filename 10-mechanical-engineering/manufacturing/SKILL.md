---
name: manufacturing
description: Design parts that can be made and assembled - process selection, design-for-manufacture rules, tolerance stack-up (worst case and statistical), fits and surface finish, with a runnable stack-up calculator. Use when a drawing is expensive to make, when assemblies jam at one end of the tolerance range, or when choosing between machining, casting and additive.
origin: Engineering-Intelligence/engineering-skills
---

# 1. Definition and objectives

A drawing is a contract with a process. This skill connects the geometry to the
process that will make it, and the tolerances to the assembly that must work at
both extremes.

Taxonomy subdomain: `mech.manufacturing` (prerequisites `mech.cad`,
`mech.materials-mechanics`).

# 2. Prerequisite knowledge

- Machining, casting, forming and additive processes
- Tolerances, fits and surface finish
- Datums and GD&T
- Cost and cycle time drivers

# 3. Level classification

| Level | Capability |
|---|---|
| 1 Basic | Read a drawing; name the process for a simple part |
| 2 Intermediate | Apply DFM rules; do a tolerance stack-up; choose a fit |
| 3 Advanced | Process capability, cost modelling, design for assembly |
| 4 Expert | New processes or DFM methods with measured cost/quality gains |

This skill is written at **level 2**.

# 4. Tools and dependencies

```
tools/stack.py    worst-case and RSS stack-up against a specification
tests/test_stack.py
```

Arithmetic on stated tolerances. It does not know your process capability; the
statistical result assumes independent, centred variables, which is a claim to
verify.

# 5. Engineering methodology

1. **Choose the process** from quantity, material, geometry and finish.
2. **Apply DFM rules** for that process before detailing.
3. **Set tolerances from function**, not from habit or "as tight as possible".
4. **Stack the dimensions** worst case first, then statistically.
5. **Check the assembly at both extremes**, including the fit.
6. **Quote the cost drivers**: setup, material, tolerance, finish, volume.

# 6. Practical implementation procedures

1. Compute the stack:

   ```sh
   python3 tools/stack.py check --nominal 10,5,2 --tol 0.1,0.05,0.02 \
     --spec-min 16.8 --spec-max 17.2
   # nominal 17.0000  worst ±0.1700  RSS ±0.1136
   # worst case [16.8300, 17.1700]
   # statistical [16.8864, 17.1136]
   # worst fits True  RSS fits True
   ```

2. If the worst case fails, decide: tighten the critical dimension, change the
   datum, or accept a statistical assembly with process control.
3. A statistical claim requires measured capability (`Cp/Cpk`), not hope.
4. Choose the fit from the function: clearance, transition or interference.
5. Specify surface finish only where it matters (sealing, sliding, fatigue).
6. Review the drawing against the process's DFM checklist.

**Acceptance:** process justified, DFM reviewed, stack-up computed both ways, fit
and finish specified.

**Stop condition:** the assembly only works statistically and the process is not
controlled — stop; design for worst case or add adjustment. **Rollback:** keep the
previous drawing revision until the new one is quoted and built.

# 7. Common mistakes and debugging

| Symptom | Cause | Fix |
|---|---|---|
| Expensive part | tight tolerance everywhere | tolerance only where functional |
| Assembly jams sometimes | worst case ignored | stack-up, or control the process |
| Cannot machine the corner | internal sharp corner | add tool radius |
| Casting has porosity in a boss | uneven section | uniform wall, fillets |
| Print part anisotropic | layer orientation ignored | orient for load |
| Surface finish cost | blanket callout | specify by function |
| Datum ambiguity | conflicting references | one datum scheme |

# 8. Real-world examples

Three parts stack to a nominal 17.0 mm with tolerances 0.10, 0.05 and 0.02:

```
worst case  [16.83, 17.17]
statistical [16.89, 17.11]
```

Against a 16.8–17.2 spec, both pass. Widen each tolerance to 0.10 and the worst
case becomes [16.7, 17.3] — outside the spec — while the statistical range is
still [16.83, 17.17]. A statistical assembly would pass most units and jam on the
tails, which is exactly the failure that appears in production and not in the
prototype.

## The DFM trade

A pocket with a 2 mm internal corner needs a 2 mm end mill, which is slow and
deflects. A 3 mm corner radius can use a 6 mm cutter and cost half as much. The
radius is a functional non-issue and a cost decision; this is where DFM earns its
place.

# 9. Safety and reliability considerations

- Interference fits store energy; assembly and disassembly need a procedure.
- Sharp corners and burrs are handling hazards; specify deburring.
- Process changes (new supplier, new machine) invalidate capability assumptions.
- Safety-critical dimensions need inspection, not sampling alone.

# 10. Assessment and validation

- `python3 -m unittest discover -s tests` passes.
- Given an assembly, the learner computes both stack-ups and chooses a fit.
- The drawing is reviewed against the chosen process's DFM rules.

# 11. Sources and attribution

- Kalpakjian & Schmid, *Manufacturing Engineering and Technology* — processes.
- Boothroyd et al., *Product Design for Manufacture and Assembly* — DFM/DFA.
- ASME Y14.5 — dimensioning and tolerancing.
- `quality-engineering` — capability and SPC behind a statistical claim.

# 12. Competency requirements for progression

- **L1:** read a drawing, name a process.
- **L2:** DFM rules, stack-up, fits and finish.
- **L3:** capability, cost modelling, design for assembly.
- **L4:** new processes or DFM methods with measured gains.
