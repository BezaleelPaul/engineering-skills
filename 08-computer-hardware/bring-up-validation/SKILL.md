---
name: bring-up-validation
description: Take a new board from power-on to qualified - bring-up order, fault isolation, test coverage and escape rate, DPPM and manufacturing test, with a runnable calculator. Use when the first prototypes arrive, when a test plan needs a number, or when a defect escapes to the field.
origin: Engineering-Intelligence/engineering-skills
---

# 1. Definition and objectives

Bring-up is a sequence of hypotheses: power, clock, reset, bus, memory, firmware.
Validation is the evidence that the sequence holds across units. This skill orders
the work and quantifies coverage.

Taxonomy subdomain: `hw.bring-up-validation` (prerequisites `hw.motherboard-design`,
`el.hardware-verification`).

# 2. Prerequisite knowledge

- Power sequencing and resets
- Debug interfaces and boot ROMs
- Test coverage concepts
- Manufacturing test methods

# 3. Level classification

| Level | Capability |
|---|---|
| 1 Basic | Power a board safely; find the first rail |
| 2 Intermediate | Bring up a board; write a test plan; compute coverage and DPPM |
| 3 Advanced | Qualification programmes, yield analysis, field returns |
| 4 Expert | Test architectures with measured escape reduction |

This skill is written at **level 2**.

# 4. Tools and dependencies

```
tools/bringup.py    cumulative coverage, DPPM, residual defects
tests/test_bringup.py
```

Coverage arithmetic. It does not measure coverage; the test plan and the fault
model do, and the calculator turns them into an escape estimate.

# 5. Engineering methodology

1. **Power first, current-limited**, and check every rail before connecting loads.
2. **Then clocks, reset, boot, bus, memory, firmware** — one hypothesis at a time.
3. **Isolate by bisection**: swap, bypass, probe; never change two things.
4. **Write the tests before the units arrive**, with a fault model.
5. **Measure escape rate**, not test count.

# 6. Practical implementation procedures

1. Power with a current limit and verify sequencing and ripple.
2. Bring up in order; record the first failing stage.
3. Write the test plan and compute cumulative coverage:

   ```sh
   python3 tools/bringup.py coverage --stages "0.5:10,0.8:20,0.9:30"
   # coverage 99.00%  escape 1.00%  time 60 min
   ```

4. Convert escapes to a rate:

   ```sh
   python3 tools/bringup.py dppm --escapes 2 --units 1000000
   # 2.00 DPPM
   ```

5. Estimate residual defects from the defect rate and coverage:

   ```sh
   python3 tools/bringup.py residual --units 10000 --defect-rate 0.01 \
     --coverage 0.99
   # residual 1.00 units  (100 DPPM)
   ```

6. Track field returns against the estimate; the gap is the model error.
7. Record the sequence, the coverage and the escapes.

**Acceptance:** bring-up ordered and recorded, test plan with coverage, escape rate
measured.

**Stop condition:** a rail or a part is damaged — stop; powering through destroys
the evidence and the next board. **Rollback:** revert to the last known-good board
configuration.

# 7. Common mistakes and debugging

| Symptom | Cause | Fix |
|---|---|---|
| Magic smoke | no current limit | current-limited supply |
| Works sometimes | marginal timing/rail | margin test at corners |
| Two changes at once | no isolation | one hypothesis per step |
| High field escapes | coverage gap | fault model, add tests |
| Test time too long | redundant tests | coverage per minute |
| Same failure twice | root cause not found | bisect, don't swap |
| Passing units fail later | no burn-in | qualification at temperature |

# 8. Real-world examples

Three stages covering 50%, 80% and 90% of a fault model give
`1 − 0.5×0.2×0.1 = 99%` cumulative coverage in 60 minutes. A fourth stage may add
0.5% for another 30 minutes; the marginal return is the decision.

At a 1% defect rate and 99% coverage, 10,000 units leave about 1 defect — 100 DPPM.
Drop coverage to 95% and the same units leave 5. Coverage is a purchasing decision
as much as an engineering one.

# 9. Safety and reliability considerations

- Current-limited power and eye protection for first power-on.
- Thermal cameras and finger checks are not a substitute for measurement.
- Burn-in at temperature finds marginal parts that bench tests miss.
- Field returns must feed back into the fault model, not only the scrap bin.

# 10. Assessment and validation

- `python3 -m unittest discover -s tests` passes.
- Given a fault model, the learner computes coverage and residual defects.
- Field return rate is compared with the estimate.

# 11. Sources and attribution

- `el.hardware-verification` — testbenches and coverage.
- `hw.motherboard-design` — the board being brought up.
- `quality-engineering` — capability and inspection.
- `se.testing` — coverage and test design.

# 12. Competency requirements for progression

- **L1:** safe first power.
- **L2:** ordered bring-up, test plan, coverage/DPPM.
- **L3:** qualification and yield.
- **L4:** test architectures with measured escape reduction.
