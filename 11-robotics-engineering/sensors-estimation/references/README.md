# References

- Thrun, Burgard & Fox, *Probabilistic Robotics* — Bayes filters, Kalman, EKF.
- Barfoot, *State Estimation for Robotics* — rigorous estimation.
- `ee.measurement` — calibration and uncertainty.
- `rob.slam` — using estimates to build maps.

## Tool limits

`kalman.py` is scalar and linear. Real systems need covariance matrices,
linearisation (EKF) or sigma points (UKF), and outlier handling.
