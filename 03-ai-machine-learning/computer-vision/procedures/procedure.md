# Procedure: build a vision pipeline

1. Fix the contract: resolution, channels, classes, latency, environment.
2. Compute layer geometry and parameters before writing the model.
3. Check the receptive field against the object size.
4. Choose the metric: accuracy, IoU, mAP with a stated threshold.
5. Augment what varies in deployment.
6. Train with a held-out split and a baseline.
7. Measure latency and power on the target device.
8. Test on deployment images with the real optics and lighting.
9. Re-evaluate after quantisation or conversion.

**Acceptance:** shapes correct, metric appropriate, latency measured, deployment
images tested.

**Stop:** latency target cannot be met at the required accuracy.

**Rollback:** keep the previous model until the new one passes deployment images.
