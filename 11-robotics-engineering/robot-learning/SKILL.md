---
name: robot-learning
description: Evaluate a learned robot policy honestly - imitation versus reinforcement, sim-to-real and domain randomisation, success rates with confidence intervals, and variance across seeds and objects, with a runnable policy evaluator. Use when a policy "works" in the demo, when comparing two checkpoints, or when deciding whether a success rate is real.
origin: Engineering-Intelligence/engineering-skills
---

# 1. Definition and objectives

A robot policy is a distribution over behaviour, and a demo is one sample. This
skill turns "it worked" into a rate with an interval, and separates a real
improvement from noise.

Taxonomy subdomain: `rob.robot-learning` (prerequisites `ai.reinforcement-learning`,
`rob.dynamics-control`).

# 2. Prerequisite knowledge

- Imitation learning and behaviour cloning
- Reinforcement learning for control
- Distribution shift and compounding error
- Binomial sampling and confidence intervals

# 3. Level classification

| Level | Capability |
|---|---|
| 1 Basic | Run a policy in simulation; explain imitation vs RL |
| 2 Intermediate | Train on demonstrations; evaluate success with intervals |
| 3 Advanced | Sim-to-real, domain randomisation, data collection strategy |
| 4 Expert | Methods or benchmarks advancing real-world capability |

This skill is written at **level 2**.

# 4. Tools and dependencies

```
tools/eval.py    Wilson interval for a success rate; two-policy comparison
tests/test_eval.py
```

Statistics only. It does not run a policy or a simulator; it answers "is this rate
distinguishable from that one, given the trials run".

# 5. Engineering methodology

1. **Define success** before running trials, including partial success.
2. **Fix the evaluation set**: objects, poses, lighting, start states.
3. **Run enough trials** for the effect you care about.
4. **Report the interval**, not just the point estimate.
5. **Separate seeds from test trials**: seeds for training stability, trials for
   policy performance.
6. **Test transfer** on held-out objects and positions.

# 6. Practical implementation procedures

1. Write the success criterion and the trial protocol.
2. Evaluate:

   ```sh
   python3 tools/eval.py success --successes 42 --trials 50
   # success 0.840  95% CI [0.714, 0.917]  n=50
   ```

3. Compare two checkpoints:

   ```sh
   python3 tools/eval.py compare --a 30/50 --b 42/50
   # A 0.600  B 0.840  difference +0.240 [+0.070, +0.410]
   # separated
   ```

4. If the intervals overlap, the difference is not established; run more trials or
   report it as inconclusive.
5. Randomise the order of trials and the object placement to avoid drift.
6. Record simulator version, seed set and evaluation set with the number.

**Acceptance:** success defined, ≥30 trials per condition, interval reported,
held-out objects tested.

**Stop condition:** the policy only succeeds in the training configuration — stop
and report the scope, not the headline rate. **Rollback:** keep the previous
checkpoint and the evaluation logs.

# 7. Common mistakes and debugging

| Symptom | Cause | Fix |
|---|---|---|
| "Works" from three demos | no trial count | run ≥30 trials, report CI |
| 90% vs 80% claimed | intervals overlap | more trials or call it inconclusive |
| Great in sim, fails real | distribution shift | randomise, calibrate, test real |
| Improves every seed | evaluation set leaked into training | hold out objects/poses |
| Success defined post hoc | criterion moved to fit | define before trials |
| One seed reported | training variance hidden | report seed range |
| Trials not independent | same start repeated | randomise starts |

# 8. Real-world examples

Two checkpoints on 50 trials each:

```
A 30/50 = 0.60  [0.46, 0.72]
B 42/50 = 0.84  [0.71, 0.92]
difference +0.24, 95% CI [+0.07, +0.41] → separated
```

The improvement is real at this sample size. On 20 trials each, the same rates
would overlap and the honest conclusion would be "promising, not established" —
which is a different sentence in a report.

# 9. Safety and reliability considerations

- A policy that fails 1 in 20 is not safe for a 1-in-10⁶ requirement.
- Report failures, not only successes; the failure mode matters more than the rate.
- Distribution shift is the dominant real-world failure; test it explicitly.
- Keep a deterministic fallback and a hardware stop independent of the policy.

# 10. Assessment and validation

- `python3 -m unittest discover -s tests` passes.
- Given two checkpoints, the learner reports rates with intervals and a verdict.
- The evaluation set and protocol are recorded and reproducible.

# 11. Sources and attribution

- Sutton & Barto, *Reinforcement Learning* — the learning foundations.
- Zhao et al., *ACT/ALOHA* — imitation for fine manipulation.
- `res.statistics` — binomial intervals and power.
- `rob.dynamics-control` — the controller under the policy.

# 12. Competency requirements for progression

- **L1:** run a policy and explain imitation vs RL.
- **L2:** evaluate with intervals and compare checkpoints.
- **L3:** sim-to-real, randomisation and data strategy.
- **L4:** methods or benchmarks with real-world gains.
