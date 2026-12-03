---
name: rtl-design-review
description: Review synthesizable RTL before simulation and synthesis - clocking and reset strategy, blocking vs nonblocking assignment, latch inference, case defaults, and a repeatable lint gate. Use when writing or reviewing Verilog/SystemVerilog modules, preparing for synthesis or tapeout, or debugging a design that simulates but infers latches.
origin: Engineering-Intelligence/engineering-skills
---

# 1. Definition and objectives

Catch the RTL defects that pass a quick read but break in synthesis or silicon.
Taxonomy subdomain: `semi.rtl-design`, with `el.hardware-verification`.

Objectives: a module is reviewable against a checklist, and the mechanical part
is enforced by a runnable lint gate rather than reviewer memory.

# 2. Prerequisite knowledge

- Combinational vs sequential logic, setup/hold intuition
- Verilog/SystemVerilog syntax: `always_ff`, `always_comb`, sensitivity lists
- Clock domains, resets, and metastability
- `el.digital-logic`

# 3. Level classification

| Level | Capability |
|---|---|
| 1 Basic | Write synthesizable combinational and clocked modules |
| 2 Intermediate | Review RTL against a checklist and prove it with simulation + lint |
| 3 Advanced | Design for timing/power/area targets, CDC and asynchronous interfaces |
| 4 Expert | Create RTL architectures or methodology with measured PPA gains |

This skill is written at **level 2**.

# 4. Tools and dependencies

```
tools/rtl_lint.py      heuristic lint (assignments, case defaults, latch risk)
tests/test_rtl_lint.py
```

Pair it with a real toolchain before sign-off: `verilator --lint-only`,
`iverilog`/`sv2v` for elaboration, and synthesis for the final check. The bundled
linter is a fast pre-check, not a replacement.

# 5. Engineering methodology

1. **One clock per `always_ff` block.** Multi-clock logic in one block is a
   review defect, not a style choice.
2. **Reset strategy is explicit**: async assert/sync deassert, or fully
   synchronous; documented per domain.
3. **Blocking for combinational, nonblocking for sequential.** Mixing them
   produces simulation/synthesis mismatches.
4. **Every `case` has a `default`**; every combinational path assigns every
   output in every branch, or a latch is inferred.
5. **Mechanical checks run in CI**; human review spends its attention on
   architecture, not semicolons.

# 6. Practical implementation procedures

1. Read the module interface: clocks, resets, handshakes, parameters.
2. Run the lint gate and record findings:

   ```sh
   python3 tools/rtl_lint.py rtl/my_module.sv
   ```

3. Classify each finding: real defect, false positive, or style.
4. Check the reset and clocking strategy against the checklist:

   - every sequential block has a reset (or a documented reason not to)
   - no `negedge` reset mixed with `posedge` logic without intent
   - CDC paths have synchronisers

5. Run elaboration and a real linter:

   ```sh
   verilator --lint-only -Wall rtl/my_module.sv
   ```

6. Simulate the specific defect class you touched (e.g. a case with a new state).
7. Synthesise a small top and inspect the inferred latch/register report.

**Acceptance:** zero unexplained lint findings, clean elaboration, and the
synthesis report shows no unintended latches.

**Stop condition:** unintended latch or CDC path without synchroniser — stop and
fix before simulation sign-off. **Rollback:** revert the module to the last
synthesised revision; do not patch timing with constraints.

# 7. Common mistakes and debugging

| Symptom | Cause | Fix |
|---|---|---|
| Simulation passes, silicon fails | blocking assignment in clocked block | use `<=`; re-run with lint |
| Latch inferred | combinational `case`/`if` missing a branch | `default` + assign all outputs |
| X in simulation | reset missing or multiple drivers | single driver, explicit reset |
| Works at 50 MHz, fails at 100 | long combinational path | pipeline; check timing report |
| Two always blocks drive one signal | copy-paste | one driver per signal |
| CDC data corruption | no synchroniser | 2FF synchroniser or async FIFO |

# 8. Real-world examples

A state machine that "works" in simulation but infers a latch:

```sh
python3 tools/rtl_lint.py examples/bad_latch.sv
# examples/bad_latch.sv:4: error: case without default infers a latch
```

Adding `default: y = 1'b0;` removes the finding and the latch. The same check
catches `q = a;` inside `always @(posedge clk)`, which simulates identically to
`q <= a` in simple tests and then fails at synthesis or in silicon.

# 9. Safety and reliability considerations

- Do not "fix" timing with false paths or multicycle constraints without a
  written analysis; constraints hide bugs.
- Asynchronous resets must be synchronised on deassert to avoid recovery/removal
  violations.
- Keep the lint gate in CI; a one-time review decays.
- Never tape out on simulation alone; require lint, CDC, and synthesis reports.

# 10. Assessment and validation

- `python3 -m unittest discover -s tests` passes.
- Given a module with seeded defects, the learner finds all of them and fixes
  them with a regression test.
- `verilator --lint-only -Wall` is clean, and the synthesis report has no
  unintended latches.

# 11. Sources and attribution

- *RTL Modeling with SystemVerilog for Simulation and Synthesis* (Sutherland,
  Mills) — assignment and coding rules.
- lowRISC Verilog style guide — widely used review conventions.
- OpenROAD documentation — RTL-to-GDS flow and what synthesis expects.
- Taxonomy: `semi.rtl-design`, prerequisites `el.digital-logic` and
  `el.hardware-verification`.

# 12. Competency requirements for progression

- **L1:** write a synthesizable module and simulate it.
- **L2:** review against this checklist and run the lint/elaboration gate.
- **L3:** close timing across corners and handle CDC in a real design.
- **L4:** contribute architectures or methodology with measured PPA gains.
