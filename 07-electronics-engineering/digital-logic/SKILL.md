---
name: digital-logic
description: Prove combinational logic correct before it reaches RTL - truth tables, Boolean identities, De Morgan, equivalence and satisfiability checks with a runnable evaluator. Use when simplifying a gate network, reviewing a mux/decoder/carry function, checking two implementations are equivalent, or finding the input that breaks an expression.
origin: Engineering-Intelligence/engineering-skills
---

# 1. Definition and objectives

Combinational logic has one acceptance criterion: for every input assignment, the
output matches the specification. This skill makes that exhaustive check cheap
and catches the algebra errors that survive a code review.

Taxonomy subdomain: `el.digital-logic` (prerequisite for `semi.rtl-design` and
`el.hardware-verification`, and the second foundation the orchestrator flagged).

# 2. Prerequisite knowledge

- Binary variables, truth tables, AND/OR/NOT
- Sum-of-products and product-of-sums forms
- Karnaugh maps (for manual minimisation)
- Two's complement (for arithmetic blocks)
- `xd.applied-physics` is not required; this is discrete from the start

# 3. Level classification

| Level | Capability |
|---|---|
| 1 Basic | Build a truth table and write the SOP expression |
| 2 Intermediate | Prove equivalence, minimise, and catch precedence/De Morgan errors |
| 3 Advanced | Design timing-aware logic, clock-domain crossings, formal properties |
| 4 Expert | New logic families, verification methods or minimisation techniques |

This skill is written at **level 2**.

# 4. Tools and dependencies

```
tools/logic.py      table / check / tautology / satisfy, 8-variable limit
tests/test_logic.py
```

The evaluator is exhaustive (2ⁿ rows), so equivalence is a proof for the given
variables, not a sample. It says nothing about timing, glitches or unknown (X)
values.

# 5. Engineering methodology

1. **Write the specification as a truth table** before writing gates.
2. **Derive the expression**, then minimise (K-map or algebraic).
3. **Prove equivalence** between the minimised form and the specification.
4. **Check don't-cares** are genuinely don't-care; an unassigned input in
   hardware becomes a latch or a random output.
5. **Then** hand it to RTL review (`rtl-design-review`) for assignment and
   timing rules.

# 6. Practical implementation procedures

1. Enumerate inputs and the required output for each row.
2. Write the candidate expression.
3. Print the truth table and compare row by row:

   ```sh
   python3 tools/logic.py table "A & B | ~A & C"
   ```

4. Prove the implementation matches the specification:

   ```sh
   python3 tools/logic.py check "(A & B) | (C & (A ^ B))" \
                                "(A & B) | (B & C) | (A & C)"
   # EQUIVALENT
   ```

5. Check tautology/contradiction for invariants:

   ```sh
   python3 tools/logic.py tautology "A | ~A"
   ```

6. Find a counterexample when a claim fails:

   ```sh
   python3 tools/logic.py satisfy "A & B & ~(A & B)"
   # UNSATISFIABLE
   ```

**Acceptance:** equivalence returns `EQUIVALENT` for the specification, and every
don't-care is documented or tied to a defined value.

**Stop condition:** a counterexample exists — stop and fix the expression; do not
add a special case in RTL. **Rollback:** return to the truth table; the table is
the contract.

# 7. Common mistakes and debugging

| Symptom | Cause | Fix |
|---|---|---|
| `A ^ B` behaves like OR | XOR is 1 only when inputs differ | check the truth table |
| De Morgan gives the wrong polarity | `~(A & B)` is `~A | ~B`, not `~A & ~B` | run `check` |
| Parser skips an operand | `value or rhs()` short-circuits in Python | parse both sides first; this exact bug shipped in the tool and is now tested |
| Output undefined for one input | don't-care treated as don't-care in RTL | assign it explicitly |
| Minimised form fails at a corner | K-map grouping error | equivalence check over all rows |
| Works in simulation, glitches in hardware | static equivalence ignores hazards | add timing analysis; static check is necessary, not sufficient |

# 8. Real-world examples

A full-adder carry-out can be written two ways:

```sh
python3 tools/logic.py check "(A & B) | (Cin & (A ^ B))" \
                             "(A & B) | (B & Cin) | (A & Cin)"
# EQUIVALENT
```

That is a proof over all 8 input rows — the carry function is the majority of the
three inputs. The same command catches the common error of writing
`(A & B) | (Cin & (A | B))`, which is *not* equivalent; `satisfy` prints the
counterexample row.

# 9. Safety and reliability considerations

- Exhaustive equivalence covers combinational function only; it does not prove
  timing, metastability or clock-domain behaviour.
- Never leave an input unassigned in a `case` that drives a signal; see
  `rtl-design-review` for the latch consequence.
- For safety-related logic, require both an equivalence proof and a simulation
  with the real timing model.
- Unknown (X) propagation is a four-state problem; this tool is two-state.

# 10. Assessment and validation

- `python3 -m unittest discover -s tests` passes.
- Given a specification and an implementation, the learner produces a truth
  table, an equivalence proof, and a counterexample for a faulty variant.
- A reviewer can rerun the commands and get identical results.

# 11. Sources and attribution

- Harris & Harris, *Digital Design and Computer Architecture* — Boolean algebra,
  combinational blocks, verification expectations.
- *nand2tetris* — building logic from NAND upward.
- ESR taxonomy: `el.digital-logic`, prerequisites `ee.circuit-fundamentals`.

# 12. Competency requirements for progression

- **L1:** truth table and SOP for a small function.
- **L2:** minimise, prove equivalence, and detect a seeded algebra error.
- **L3:** design timing-aware logic and formal properties for a block.
- **L4:** contribute a verification or minimisation method with measured impact.
