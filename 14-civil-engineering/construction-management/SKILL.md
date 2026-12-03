---
name: construction-management
description: Run a construction project on evidence - work breakdown, critical path, earned value cost and schedule indices, forecasts and change control, with a runnable calculator. Use when a project is late or over budget, when progress is reported as a percentage, or when a forecast needs a number.
origin: Engineering-Intelligence/engineering-skills
---

# 1. Definition and objectives

Construction management turns scope into a schedule, a budget and a forecast. This
skill computes earned value indices and the forecast, which is the difference
between "mostly done" and a defensible position.

Taxonomy subdomain: `civ.construction-management` (prerequisite
`xd.engineering-economics`).

# 2. Prerequisite knowledge

- Work breakdown and sequencing
- Critical path method
- Cost control
- Contracts and change

# 3. Level classification

| Level | Capability |
|---|---|
| 1 Basic | Build a WBS and a simple schedule |
| 2 Intermediate | CPM, earned value, forecasts, change control |
| 3 Advanced | Programme management, risk, claims |
| 4 Expert | Delivery systems with measured performance |

This skill is written at **level 2**.

# 4. Tools and dependencies

```
tools/evm.py    CPI, SPI, EAC, ETC, VAC
tests/test_evm.py
```

Earned value arithmetic. It does not replace the schedule or the cost system; it
turns their numbers into a forecast.

# 5. Engineering methodology

1. **Break the work down** to manageable packages.
2. **Sequence and schedule** with the critical path.
3. **Measure earned value** against the plan.
4. **Forecast** with CPI and SPI, and state the assumption.
5. **Control change** and re-baseline explicitly.

# 6. Practical implementation procedures

1. Earned value:

   ```sh
   python3 tools/evm.py evm --bac 1000000 --pv 400000 --ev 350000 --ac 380000
   # CPI 0.921  SPI 0.875  EAC 1085714  VAC -85714
   ```

2. `CPI < 1` means spending more than earned; `SPI < 1` means behind schedule.
3. Forecast EAC = BAC/CPI and state that it assumes the current efficiency
   continues.
4. Check the critical path; progress off the critical path does not recover time.
5. Control changes: scope, time and cost together.
6. Record the baseline, the data date and the forecast.

**Acceptance:** baseline and data date stated, indices computed, forecast and
assumption recorded.

**Stop condition:** the forecast exceeds the approved budget without an approved
change — stop and re-baseline or reduce scope. **Rollback:** keep the previous
baseline and forecast.

# 7. Common mistakes and debugging

| Symptom | Cause | Fix |
|---|---|---|
| "90% done" for months | no earned value | measure EV objectively |
| Cost overrun hidden | AC not updated | actual costs |
| Schedule slip | critical path ignored | resource the critical path |
| Forecast optimistic | best-case assumption | use CPI/SPI, state it |
| Change not priced | scope creep | change control |
| Progress off critical path | wrong focus | reschedule |

# 8. Real-world examples

`BAC = 1,000,000`, `PV = 400,000`, `EV = 350,000`, `AC = 380,000`: `CPI = 0.921`
and `SPI = 0.875`. The project is behind and over. The forecast at the current
efficiency is `1,000,000/0.921 ≈ 1,085,714`, an overrun of about 86,000.

The honest sentence is: "at the current rate, we finish 14% over budget." A
"we'll recover" without a critical-path plan is not a forecast.

# 9. Safety and reliability considerations

- Schedule pressure is a safety risk; do not trade safety for dates.
- Change control protects quality as well as cost.
- Payment and contract terms drive behaviour; align them with the plan.
- Site records are evidence in disputes.

# 10. Assessment and validation

- `python3 -m unittest discover -s tests` passes.
- Given progress data, the learner computes CPI, SPI and EAC.
- The forecast is compared with the actual final cost.

# 11. Sources and attribution

- PMI, *A Guide to the Project Management Body of Knowledge*.
- `xd.engineering-economics` — cost and value.
- `ind.production-planning` — scheduling.
- `civ.structural-design` — the scope being built.

# 12. Competency requirements for progression

- **L1:** WBS and schedule.
- **L2:** CPM, EVM, forecasts, change.
- **L3:** programme and claims.
- **L4:** delivery systems with measured performance.
