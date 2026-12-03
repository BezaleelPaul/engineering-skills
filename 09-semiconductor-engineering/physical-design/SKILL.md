---
name: physical-design
description: Turn a netlist into a manufacturable layout - floorplanning and core area, placement and clock trees, wire RC delay and routing, timing closure and signoff, with a runnable calculator. Use when a block does not close timing, when area is over budget, or when a wire delay is being ignored.
origin: Engineering-Intelligence/engineering-skills
---

# 1. Definition and objectives

Physical design is the step where logic becomes geometry and delay becomes
distance. This skill computes the area a gate count implies and the delay a wire
adds, so the layout conversation starts with numbers.

Taxonomy subdomain: `semi.physical-design` (prerequisites `semi.cmos-process`,
`semi.rtl-design`).

# 2. Prerequisite knowledge

- Standard cells and libraries
- Timing analysis: setup, hold, slack
- RC delay and Elmore
- DRC and LVS

# 3. Level classification

| Level | Capability |
|---|---|
| 1 Basic | Explain floorplan, placement, CTS and routing |
| 2 Intermediate | Estimate area and wire delay; read a timing report |
| 3 Advanced | Close timing and power on a block; signoff |
| 4 Expert | New methodologies or PPA results with measured gains |

This skill is written at **level 2**.

# 4. Tools and dependencies

```
tools/physical.py    core area from gates, Elmore wire delay
tests/test_physical.py
```

First-order estimates. Real PPA needs a placed-and-routed database with parasitics;
the tool bounds the problem before the tool runs.

# 5. Engineering methodology

1. **Floorplan from area** and the I/O and memory placement.
2. **Place for wirelength** and timing, not for neatness.
3. **Build the clock tree** to a skew and insertion budget.
4. **Route with timing**: wire delay grows with length squared.
5. **Close timing and power**, then sign off DRC/LVS.

# 6. Practical implementation procedures

1. Core area:

   ```sh
   python3 tools/physical.py area --gates 1000000 --gate-area 1.0 --utilization 0.7
   # core 1428571 um2  side 1195 um
   ```

2. Wire delay:

   ```sh
   python3 tools/physical.py wire --length 1000 --r-per-um 0.1 --c-per-um 0.2
   # R 100.0 ohm  C 200.0 fF  delay 13.80 ps
   ```

3. Double the length and the delay quadruples; long nets are a timing problem
   before they are a routing problem.
4. Budget skew and insertion delay in CTS.
5. Close setup and hold; check power and IR drop.
6. Sign off with extraction, DRC and LVS.

**Acceptance:** area and wire budgets stated, timing closed, signoff clean.

**Stop condition:** the block cannot close at the target frequency with the
available wire delay — stop and change the floorplan or pipeline. **Rollback:**
keep the last closed database.

# 7. Common mistakes and debugging

| Symptom | Cause | Fix |
|---|---|---|
| Area over budget | low utilisation or large cells | floorplan, cell choice |
| Setup fails on long nets | wire delay | placement, buffering, pipeline |
| Hold fails after CTS | skew too large | skew targets, useful skew |
| IR drop | power grid too weak | more straps, decap |
| DRC explosion | routing congestion | spread, layer assignment |
| Timing closes then fails | extraction corner | signoff at all corners |

# 8. Real-world examples

A million gates at 1 µm² each and 70% utilisation need 1.43 mm² — a 1.2 mm square.
At 50% utilisation the side grows to 1.4 mm, which may push the block over its
budget before any timing work starts.

A 1 mm wire at 0.1 Ω/µm and 0.2 fF/µm has 100 Ω and 200 fF, an Elmore delay of
about 13.8 ps. At 2 mm it is 55 ps. At a 1 GHz target, that single net is 5% of the
period, and it is why placement matters as much as logic depth.

# 9. Safety and reliability considerations

- Electromigration limits current density; check the power grid.
- ESD structures are part of the layout, not an afterthought.
- Latch-up needs guard rings and well taps.
- Signoff must include all corners; one corner is not closure.

# 10. Assessment and validation

- `python3 -m unittest discover -s tests` passes.
- Given a gate count and target, the learner estimates area and wire delay.
- A timing report and DRC/LVS confirm the design.

# 11. Sources and attribution

- Weste & Harris, *CMOS VLSI Design* — layout and timing.
- Kahng, Lienig, Markov & Hu, *VLSI Physical Design*.
- `semi.rtl-design` — the netlist being implemented.
- `semi.cmos-process` — the rules.

# 12. Competency requirements for progression

- **L1:** the physical design flow.
- **L2:** area and wire estimates, timing reports.
- **L3:** closure and signoff.
- **L4:** methodology or PPA results.
