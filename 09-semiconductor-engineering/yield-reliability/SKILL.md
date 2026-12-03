---
name: yield-reliability
description: Predict how many parts work and how long they last - defect-limited yield models, die area and redundancy, burn-in and Arrhenius acceleration, FIT and qualification, with a runnable calculator. Use when quoting a yield, when deciding whether burn-in pays, or when a life claim needs an acceleration factor.
origin: Engineering-Intelligence/engineering-skills
---

# 1. Definition and objectives

Yield is a defect statistics problem; reliability is a time-to-failure problem.
This skill computes both from first-order models, so the production and life
conversations start with numbers.

Taxonomy subdomain: `semi.yield-reliability` (prerequisites `semi.cmos-process`,
`res.statistics`).

# 2. Prerequisite knowledge

- Probability and the Poisson distribution
- Defect density and critical area
- Arrhenius kinetics
- Failure distributions and FIT

# 3. Level classification

| Level | Capability |
|---|---|
| 1 Basic | Explain defect density and yield |
| 2 Intermediate | Yield models, redundancy, Arrhenius, FIT |
| 3 Advanced | Yield learning, reliability physics, qualification plans |
| 4 Expert | Models or programmes with measured yield and life gains |

This skill is written at **level 2**.

# 4. Tools and dependencies

```
tools/yield.py    Poisson/Murphy/Seeds yield, Arrhenius acceleration
tests/test_yield.py
```

Closed-form models. Real yield needs critical-area analysis and defect inspection;
real life needs mission-profile testing. The tools bound both.

# 5. Engineering methodology

1. **Separate random defects from systematic** failures.
2. **Use the model that fits the line**; Poisson is optimistic at high density.
3. **Price redundancy** against the yield it recovers.
4. **Accelerate with a known mechanism**, not a generic factor.
5. **Report FIT with the confidence interval** and the test conditions.

# 6. Practical implementation procedures

1. Yield for a defect density and die area:

   ```sh
   python3 tools/yield.py wafer --defect-density 0.5 --area 1.0
   # yield Poisson 0.607  Murphy 0.619  Seeds 0.667
   ```

2. Acceleration factor:

   ```sh
   python3 tools/yield.py arrhenius --ea 0.7 --t-use 55 --t-stress 125
   # acceleration factor 77.6x
   ```

3. Compare models: the spread is the model uncertainty, not measurement noise.
4. Check whether redundancy is cheaper than the yield loss it prevents.
5. Convert accelerated failures to FIT at use conditions, with the interval.
6. Feed field returns back into the model.

**Acceptance:** yield model and assumptions stated, acceleration mechanism named,
FIT with interval.

**Stop condition:** the mechanism is not the one accelerated — stop; a factor
applied to the wrong failure mode is a false life claim. **Rollback:** keep the
previous model and qualification data.

# 7. Common mistakes and debugging

| Symptom | Cause | Fix |
|---|---|---|
| Yield model misses | systematic defects | defect inspection, critical area |
| Over-optimistic yield | Poisson at high D | Murphy/Seeds, clustering |
| Burn-in "improves" yield | infant mortality screened | design/process fix first |
| Life claim without mechanism | generic acceleration | identify the mechanism |
| FIT without interval | small sample | confidence bounds |
| Redundancy no gain | repair coverage low | repair algorithm and test |

# 8. Real-world examples

At `D = 0.5 defects/cm²` and 1 cm² die, Poisson gives 60.7%, Murphy 61.9%, Seeds
66.7%. A 2 cm² die at the same density gives Poisson `e^{-1} = 36.8%` — die area is
a yield decision as much as a performance one.

An activation energy of 0.7 eV accelerated from 55 °C to 125 °C gives a factor of
about 78. A 1,000-hour test at 125 °C is therefore roughly 78,000 use-hours — but
only if the failure mechanism is the one that 0.7 eV describes.

# 9. Safety and reliability considerations

- Infant mortality and wear-out are different; burn-in addresses the first.
- Safety-related failures need a hazard rate, not an average.
- Field returns are the ground truth; the model is a prior.
- Qualification must cover the mission profile, including power cycling.

# 10. Assessment and validation

- `python3 -m unittest discover -s tests` passes.
- Given defect density and area, the learner computes yield with model spread.
- A qualification test confirms the acceleration assumption.

# 11. Sources and attribution

- May & Spanos, *Fundamentals of Semiconductor Manufacturing and Process Control*.
- Jensen, *Burn-in* — screening and reliability.
- `res.statistics` — intervals and distributions.
- `semi.cmos-process` — defects originate here.

# 12. Competency requirements for progression

- **L1:** defect density and yield.
- **L2:** models, redundancy, Arrhenius, FIT.
- **L3:** yield learning and qualification.
- **L4:** programmes with measured gains.
