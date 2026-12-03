# Procedure: evaluate a SLAM run

1. Record trajectory and ground truth in a common frame.
2. Align (transform/scale) before computing error.
3. Compute ATE and RPE.
4. Inspect where the error grows; classify front-end vs back-end.
5. Test on a second sequence.
6. Record sensors, parameters and map tolerance for the task.

**Acceptance:** aligned ATE/RPE, failure mode named, second sequence tested.

**Stop:** no trustworthy ground truth.

**Rollback:** keep raw trajectories and parameters.
