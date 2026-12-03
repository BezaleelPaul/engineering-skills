---
name: sensors-estimation
description: Turn noisy sensor readings into a state estimate - Bayes update, 1D Kalman gain, process versus measurement noise, calibration and consistency checks, with a runnable filter. Use when fusing an encoder with an IMU, tuning a filter, or explaining why a measurement is being ignored.
origin: Engineering-Intelligence/engineering-skills
---

# 1. Definition and objectives

Estimation is the discipline of combining what you predicted with what you
measured, weighted by how much you trust each. This skill makes the weighting
explicit and testable.

Taxonomy subdomain: `rob.sensors-estimation` (prerequisites `res.statistics`,
`ee.measurement`).

# 2. Prerequisite knowledge

- Probability, expectation, variance
- Gaussian noise and independence
- Sensor calibration and units
- Bayes' rule

# 3. Level classification

| Level | Capability |
|---|---|
| 1 Basic | Calibrate a sensor and convert raw readings to units |
| 2 Intermediate | Implement a Kalman update, tune Q/R, check consistency |
| 3 Advanced | EKF/UKF, factor graphs, outlier handling, latency |
| 4 Expert | New estimators or sensor-fusion architectures with measured gains |

This skill is written at **level 2**.

# 4. Tools and dependencies

```
tools/kalman.py    1D predict/update with gain and variance
tests/test_kalman.py
```

Scalar state. The matrix case is the same arithmetic with covariances; the 1D
version makes the gain visible.

# 5. Engineering methodology

1. **Characterise the sensor**: noise, drift, latency, units.
2. **Write the prediction** (motion model) and its uncertainty.
3. **Write the measurement model** and its uncertainty.
4. **Tune Q and R from data**, not from hope.
5. **Check consistency**: normalised innovation should be ~1.

# 6. Practical implementation procedures

1. Collect stationary data; compute measurement noise `R`.
2. Model motion; estimate process noise `Q`.
3. Run the filter:

   ```sh
   python3 tools/kalman.py run --mean 0 --var 1 --z 1,1.2,0.8 --r 0.5 --q 0.01
   # final mean, final var
   ```

4. Check that a precise measurement moves the estimate and a noisy one barely does.
5. Validate against ground truth or a second sensor.
6. Record sensor, sample rate and noise parameters.

**Acceptance:** fused estimate beats each sensor alone on a validation run; Q/R
documented; consistency checked.

**Stop condition:** the filter diverges or ignores a healthy sensor — stop; the
model or noise parameters are wrong. **Rollback:** fall back to the raw sensor
until the model is fixed.

# 7. Common mistakes and debugging

| Symptom | Cause | Fix |
|---|---|---|
| Estimate lags reality | Q too small | increase process noise |
| Estimate jumps to noise | R too small | measure sensor noise |
| Filter diverged | model sign/units error | check prediction equation |
| Two sensors disagree | calibration or frame | calibrate, align frames |
| Works static, fails moving | latency unmodelled | include delay |
| Gain > 1 | variance/q misuse | check formula, positive variances |

# 8. Real-world examples

Prior mean 0 with variance 1, measurement 2 with variance 1:

```
gain 0.5, mean 1.0, variance 0.5
```

Equal trust averages. Measurement variance 0.01 gives gain ≈ 0.99 and the estimate
follows the sensor; measurement variance 100 gives gain ≈ 0.01 and the estimate
stays at the prediction. That is the entire idea, and every failure is a wrong Q
or R.

# 9. Safety and reliability considerations

- A confident wrong estimate is dangerous; monitor innovations.
- Reject outliers explicitly; a single bad reading can poison the state.
- Latency between measurement and use must be modelled.
- Calibration drifts; schedule it.

# 10. Assessment and validation

- `python3 -m unittest discover -s tests` passes.
- Given a dataset, the learner estimates Q/R and shows the fused RMSE is lower.
- Consistency (NEES/NIS) is reported.

# 11. Sources and attribution

- Thrun, Burgard & Fox, *Probabilistic Robotics* — Bayes filters and Kalman.
- Barfoot, *State Estimation for Robotics* — estimation theory.
- `ee.measurement` — sensor noise and calibration.

# 12. Competency requirements for progression

- **L1:** calibrate and convert readings.
- **L2:** Kalman update with tuned Q/R.
- **L3:** EKF/UKF and robust fusion.
- **L4:** new estimators with measured gains.
