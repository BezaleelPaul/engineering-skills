---
name: computer-vision
description: Build and check a vision pipeline - convolution geometry and parameter counts, receptive field, IoU and detection metrics, augmentation and deployment constraints, with a runnable calculator. Use when a feature map has the wrong shape, when comparing detection boxes, or when deciding why a model that scores well fails on the line.
origin: Engineering-Intelligence/engineering-skills
---

# 1. Definition and objectives

Vision models fail for unglamorous reasons: a feature map that halves when it
should not, a box metric that rewards the wrong thing, a camera whose colour
response differs from the training set. This skill makes the geometry and the
metrics checkable.

Taxonomy subdomain: `ai.computer-vision` (prerequisite `ai.deep-learning`).

# 2. Prerequisite knowledge

- Convolution, stride, padding, dilation
- Classification and detection heads
- Precision/recall and IoU
- Image capture: exposure, lens, resolution

# 3. Level classification

| Level | Capability |
|---|---|
| 1 Basic | Explain convolution; compute output shape and parameters |
| 2 Intermediate | Build a classifier/detector; evaluate IoU/mAP; augment correctly |
| 3 Advanced | Architecture and data strategy under latency/power constraints |
| 4 Expert | New architectures or benchmarks with measured gains |

This skill is written at **level 2**.

# 4. Tools and dependencies

```
tools/vision.py    conv output size, parameter count, box IoU
tests/test_vision.py
```

Geometry and IoU only. It does not compute receptive field, FLOPs or mAP; those
follow from the same arithmetic and are described in the fundamentals.

# 5. Engineering methodology

1. **Fix the input and output contract**: resolution, channels, classes, latency.
2. **Compute the geometry** before training; most shape bugs are arithmetic.
3. **Choose the metric** that matches the task: accuracy for balanced
   classification, mAP for detection, IoU for overlap.
4. **Augment what varies** in deployment, not what does not.
5. **Test on deployment images**, not only the validation split.

# 6. Practical implementation procedures

1. Compute a layer's output:

   ```sh
   python3 tools/vision.py conv --input 224 --kernel 7 --stride 2 --padding 3
   # output 112  (effective kernel 7)
   ```

2. Count parameters for a layer:

   ```sh
   python3 tools/vision.py conv --input 224 --kernel 3 --stride 1 --padding 1 \
     --channels 3 --filters 64
   # parameters 1792
   ```

3. Compare boxes:

   ```sh
   python3 tools/vision.py iou --a 0,0,10,10 --b 5,0,15,10
   # IoU 0.3333  intersection 50.0
   ```

4. Check the receptive field grows enough to see the object.
5. Measure latency on the target device, not the training GPU.
6. Validate on deployment images with the real lens, lighting and motion blur.

**Acceptance:** shapes and parameter counts correct, metric appropriate, latency
measured on target, deployment set tested.

**Stop condition:** the required latency cannot be met at the required accuracy —
stop and change resolution/architecture, not the test set. **Rollback:** keep the
previous model until the new one passes on deployment images.

# 7. Common mistakes and debugging

| Symptom | Cause | Fix |
|---|---|---|
| Shape mismatch | stride/padding arithmetic | recompute with the formula |
| Model too slow | FLOPs at full resolution | lower resolution or prune |
| High val accuracy, poor line | distribution shift | deployment images, augmentation |
| Boxes look right, mAP low | IoU threshold mismatch | check the metric definition |
| Tiny objects missed | receptive field too small | deeper features or tiling |
| Colour-dependent model | camera white balance | colour augmentation, calibration |
| Overfits small set | too many parameters | regularise, augment, more data |

# 8. Real-world examples

A 224×224 input through a 7×7 convolution, stride 2, padding 3:

```
(224 + 6 − 7)/2 + 1 = 112
```

That is the ResNet stem: exactly halving the resolution. A 3×3 layer with
channels 3→64 has `3·3·3·64 + 64 = 1792` parameters — small, which is why early
layers are cheap and later 512→512 layers dominate.

Two boxes overlapping by half of one:

```
intersection 50, union 150, IoU 0.333
```

At an IoU threshold of 0.5 this is a miss. The box may look "close" to a human and
still fail the metric; the threshold is part of the specification.

# 9. Safety and reliability considerations

- A vision model in a safety function needs a monitored failure mode, not just
  accuracy.
- Distribution shift is the dominant field failure: new lighting, lens, season.
- Adversarial patches and spoofing are real for deployed cameras.
- Quantisation can change accuracy on rare classes; re-evaluate after conversion.

# 10. Assessment and validation

- `python3 -m unittest discover -s tests` passes.
- Given a layer spec, the learner computes shape and parameters correctly.
- A deployment-image test and a latency measurement are recorded.

# 11. Sources and attribution

- Szeliski, *Computer Vision: Algorithms and Applications* — geometry and metrics.
- He et al., *Deep Residual Learning* — the stem used in the example.
- Everingham et al., *PASCAL VOC* — IoU and mAP conventions.
- `ai.deep-learning` — training the network.

# 12. Competency requirements for progression

- **L1:** convolution arithmetic and parameters.
- **L2:** build, evaluate with IoU/mAP, augment, measure latency.
- **L3:** architecture/data strategy under constraints.
- **L4:** new architectures or benchmarks.
