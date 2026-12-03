# References

- Szeliski, *Computer Vision* — geometry, features, metrics.
- He et al., *ResNet* — the stem and residual design.
- Everingham et al., *PASCAL VOC* — IoU and mAP definitions.
- `ai.deep-learning` — training and regularisation.
- `rob.sensors-estimation` — using vision as a sensor.

## Tool limits

`vision.py` computes convolution output size, layer parameters and box IoU. It
does not compute FLOPs, receptive field, mAP, or the effect of quantisation. Those
follow from the same arithmetic but depend on the full model and the target
hardware; measure them rather than assuming.
