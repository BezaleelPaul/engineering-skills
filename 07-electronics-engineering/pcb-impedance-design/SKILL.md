---
name: pcb-impedance-design
description: Plan a controlled-impedance stackup - estimate microstrip/stripline Z0, solve trace width for a target, and budget the tolerance that matters for USB, Ethernet, DDR and RF. Use when choosing layer stackup and trace geometry, reviewing a board for impedance or return-path errors, or writing fabrication notes for a controlled-impedance board.
origin: Engineering-Intelligence/engineering-skills
---

# 1. Definition and objectives

Make every high-speed net a transmission line with a known impedance before
layout, and define how the fabricator will verify it. Taxonomy subdomain:
`el.pcb-design` (advanced branch `el.signal-integrity`).

Objectives: geometry chosen from a stackup, not guessed; impedance tolerance
stated; return path designed with the trace.

# 2. Prerequisite knowledge

- Transmission-line basics: characteristic impedance, propagation delay,
  reflection, termination
- Stackup: copper weight, dielectric thickness, εr, solder mask effects
- Schematic/layout tools (KiCad or equivalent)
- `ee.circuit-fundamentals` for RC/rise-time reasoning

# 3. Level classification

| Level | Capability |
|---|---|
| 1 Basic | Route a two-layer board with decoupling and a ground plane |
| 2 Intermediate | Design a controlled-impedance stackup and verify it with the fab |
| 3 Advanced | Design high-speed/mixed-signal boards with SI/PI simulation and TDR correlation |
| 4 Expert | Develop stackup/method that achieves measured performance beyond practice |

This skill is written at **level 2**.

# 4. Tools and dependencies

```
tools/impedance.py     microstrip/stripline Z0, width solver, delay estimate
tests/test_impedance.py
```

First-order formulas only. For production, use the fabricator's field solver and
require a TDR coupon.

# 5. Engineering methodology

1. **Start from the interface spec**, not the trace: USB 2.0 is 90 Ω differential,
   Ethernet 100 Ω, most single-ended logic 50 Ω.
2. **Pick the stackup first** (layer count, dielectric thickness, copper weight);
   width is a consequence, not an input.
3. **Keep the return path continuous.** Impedance is a property of the trace *and*
   its reference plane.
4. **Budget tolerance** from etch, dielectric, mask and copper thickness.
5. **Verify with a coupon**; simulation is a plan, measurement is the evidence.

# 6. Practical implementation procedures

1. Write the target impedance and allowed tolerance (e.g. 50 Ω ±10%).
2. Choose a stackup from the fabricator's catalogue; record εr and dielectric
   thickness per layer.
3. Solve width for the target:

   ```sh
   python3 tools/impedance.py width --kind microstrip --target 50 \
       --h 1.6 --t 0.035 --er 4.3
   # microstrip: width 2.985 mm for 50 ohm (check: 50.0 ohm)
   ```

4. Cross-check with the direct formula and, if available, the fab's solver.
5. Set the design rules: width, gap (differential), layer, reference plane.
6. Add fabrication notes: controlled-impedance layers, coupon requirement, TDR
   acceptance.
7. After assembly, measure the coupon and record the result.

**Acceptance:** solved width reproduces the target within 1 Ω in the model, the
fab confirms the stackup, and the TDR coupon is within the stated tolerance.

**Stop condition:** the fabricator cannot meet the tolerance or the stackup
changes — re-solve before routing. **Rollback:** freeze layout, do not send the
board until the coupon plan is agreed.

# 7. Common mistakes and debugging

| Symptom | Cause | Fix |
|---|---|---|
| Impedance off by 20% | used nominal εr, ignored mask/etch | use fab's process data, include mask |
| Reflections at a connector | reference plane split under the trace | reroute or stitch the plane |
| Differential pair coupling wrong | gap solved for single-ended width | solve differential geometry, not two traces |
| Works on bench, fails EMC | return path loop large | continuous ground, stitching vias |
| Different result than calculator | formula outside validity range | use a field solver for narrow/wide extremes |
| Delay mismatch | assumed air εr | use effective εr for microstrip |

# 8. Real-world examples

50 Ω microstrip on 1.6 mm FR-4 (εr 4.3, 35 µm copper):

```sh
python3 tools/impedance.py width --kind microstrip --target 50 --h 1.6 --t 0.035 --er 4.3
# width 2.985 mm

python3 tools/impedance.py microstrip --w 2.985 --h 1.6 --t 0.035 --er 4.3
# Z0 50.00 ohm, eps_eff 2.83, prop delay ~5.61 ps/mm
```

A 2.985 mm trace is unrealistic for most boards — which is the point: on 1.6 mm
FR-4, 50 Ω needs either a much thinner dielectric (4-layer stackup) or a wider
trace. The tool makes that trade-off visible before layout.

# 9. Safety and reliability considerations

- Controlled impedance is a fabrication contract; if the fab cannot measure it,
  the requirement is decorative.
- Do not mix reference planes under a high-speed net; a split plane is an
  impedance discontinuity and an EMC antenna.
- High-voltage isolation distances are outside this skill (`ee.electrical-safety`).
- Keep a coupon on every panel; without it, failures are unfalsifiable.

# 10. Assessment and validation

- `python3 -m unittest discover -s tests` passes.
- Given a stackup and a target, the learner produces width, tolerance budget,
  design rules and fab notes.
- A TDR coupon measurement falls inside the stated band, or the report explains
  the deviation.

# 11. Sources and attribution

- IPC-2221/2222 — generic and high-speed board design requirements.
- KiCad documentation — stackup and design-rule workflow.
- Bogatin, *Signal and Power Integrity — Simplified* — intuition behind the
  formulas and return-path rules.
- Taxonomy: `el.pcb-design`, prerequisites `ee.circuit-fundamentals` and
  `el.digital-logic`.

# 12. Competency requirements for progression

- **L1:** route and manufacture a simple two-layer board.
- **L2:** design and document a controlled-impedance stackup.
- **L3:** simulate SI/PI and correlate with TDR/eye measurements.
- **L4:** develop methods or reference designs with measured advantage.
