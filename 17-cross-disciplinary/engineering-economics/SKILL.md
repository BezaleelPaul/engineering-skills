---
name: engineering-economics
description: Decide between engineering options with numbers - NPV, IRR, payback, lifecycle cost and risk-adjusted comparison, with a runnable cash-flow calculator. Use when choosing a design, build-vs-buy, or replacing equipment, and when explaining why the cheapest option is not always the best.
origin: Engineering-Intelligence/engineering-skills
---

# 1. Definition and objectives

Engineering decisions are economic decisions with a physical constraint. This
skill makes the cash-flow comparison explicit and states the assumptions.

Taxonomy subdomain: `xd.engineering-economics` (prerequisite `res.statistics`).

# 2. Prerequisite knowledge

- Time value of money and discount rates
- Cash-flow conventions (t = 0)
- NPV, IRR, payback
- Lifecycle cost and residual value

# 3. Level classification

| Level | Capability |
|---|---|
| 1 Basic | Compute present value and payback for an option |
| 2 Intermediate | Compare alternatives with NPV/IRR and lifecycle cost; state risk |
| 3 Advanced | Model uncertainty, capital structure and real options |
| 4 Expert | Valuation or portfolio methods with measured decision quality |

This skill is written at **level 2**.

# 4. Tools and dependencies

```
tools/econ.py    NPV, IRR, payback
tests/test_econ.py
```

Deterministic cash flows. Uncertainty needs a scenario or Monte Carlo layer on
top; sensitivity is not optional for large decisions.

# 5. Engineering methodology

1. **Define the alternatives** including "do nothing".
2. **List all cash flows**: capex, opex, maintenance, downtime, residual value.
3. **Choose the discount rate deliberately** (cost of capital, or a hurdle rate).
4. **Compare NPV**, not just payback; payback ignores time and value after it.
5. **Test sensitivity** on the dominant assumption.
6. **Record the decision and its assumptions** so it can be reviewed.

# 6. Practical implementation procedures

1. Build the yearly cash-flow series.
2. Compute NPV:

   ```sh
   python3 tools/econ.py npv --rate 0.08 --cashflow -1000,300,300,300,300
   # NPV -6.36 at 8.00%
   ```

3. Compute IRR and payback:

   ```sh
   python3 tools/econ.py irr --cashflow -1000,300,300,300,300
   python3 tools/econ.py payback --cashflow -1000,300,300,300,300
   ```

4. If NPV is near zero at the hurdle rate, the decision hinges on an assumption —
   identify it before recommending.
5. Compare with the alternative on the same basis.
6. State the discount rate, horizon and residual value.

**Acceptance:** all alternatives on the same horizon and rate, NPV computed,
sensitivity on the dominant assumption stated.

**Stop condition:** the decision flips within plausible assumptions of one input —
stop and gather data or present it as a portfolio choice. **Rollback:** capital
decisions are versioned with the model that justified them.

# 7. Common mistakes and debugging

| Symptom | Cause | Fix |
|---|---|---|
| Cheapest wins | capex-only comparison | lifecycle cost |
| Payback used alone | ignores time value and later cash | add NPV |
| IRR ranking across scales | percentage hides size | compare NPV |
| Rate chosen to fit | post-hoc discounting | use cost of capital up front |
| Horizon mismatch | different lifetimes | common horizon or replacement chain |
| No sensitivity | false precision | vary the dominant input |

# 8. Real-world examples

A 1000-unit investment returning 300/year for four years at an 8% hurdle:

```
NPV = -6.36   (slightly negative at 8%)
IRR ≈ 7.7%    (just below the hurdle)
payback ≈ 3.33 years
```

The project is nearly break-even. A single assumption — 300 becomes 320/year —
flips the decision. That is exactly the kind of case where a sensitivity table is
the deliverable, not a yes/no.

# 9. Safety and reliability considerations

- Financial models are estimates; never present NPV as fact.
- Include downtime, spares and end-of-life costs; they are often the difference.
- A large capital decision needs an independent review of assumptions.
- Currency, tax and inflation treatment must be stated.

# 10. Assessment and validation

- `python3 -m unittest discover -s tests` passes.
- Given two options, the learner produces NPV/IRR/payback on a common basis and a
  sensitivity table.
- A reviewer can reproduce the numbers from the cash flows.

# 11. Sources and attribution

- Newnan, Eschenbach & Lavelle, *Engineering Economic Analysis* — NPV, IRR, MARR.
- Brealey, Myers & Allen, *Principles of Corporate Finance* — discounting.
- ISO 15686 — service-life planning and lifecycle cost.

# 12. Competency requirements for progression

- **L1:** present value and payback.
- **L2:** NPV comparison with sensitivity.
- **L3:** uncertainty, real options and portfolio decisions.
- **L4:** methods with measured decision quality.
