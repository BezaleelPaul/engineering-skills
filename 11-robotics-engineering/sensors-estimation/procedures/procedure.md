# Procedure: fuse a sensor

1. Calibrate and convert to SI units.
2. Estimate measurement noise from stationary data.
3. Write the motion model and estimate Q.
4. Run the filter; check gain behaviour.
5. Check innovation consistency.
6. Validate against ground truth; compare RMSE with each sensor alone.

**Acceptance:** fused RMSE lower, Q/R documented, consistency near 1.

**Stop:** divergence or ignored healthy sensor.

**Rollback:** use the raw sensor until the model is fixed.
