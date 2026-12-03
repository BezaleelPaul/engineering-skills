# Fundamentals

## Convolution output

```
W_out = floor((W_in + 2P − D(K−1) − 1) / S) + 1
```

`K` kernel, `P` padding, `S` stride, `D` dilation. The `D(K−1)+1` term is the
effective kernel; a 3×3 with dilation 2 behaves like a 5×5.

## Parameters

```
params = K² · C_in · C_out + C_out
```

The bias adds one per filter. A 3×3 layer from 512 to 512 has 2.36M parameters;
the same layer from 3 to 64 has 1.8K. Depth is cheap at the edges and expensive in
the middle.

## Receptive field

Each output depends on a region of the input. Stacking layers grows it; stride and
dilation grow it faster. If the receptive field is smaller than the object, the
model cannot see the object — a common cause of missed large structures.

## IoU

```
IoU = area(A ∩ B) / area(A ∪ B)
```

Detection matches a prediction to a ground-truth box when IoU exceeds a threshold
(0.5 is common, 0.75 is strict). A box can look close and fail the metric.

## Precision, recall and mAP

- Precision: of the detections, how many are correct.
- Recall: of the objects, how many were found.
- AP: area under the precision-recall curve at a fixed IoU.
- mAP: mean over classes and thresholds.

Report the threshold with the number; mAP@0.5 and mAP@0.5:0.95 are different
claims.

## Augmentation

Augment what varies in deployment: lighting, blur, occlusion, colour temperature,
scale. Do not augment what is physically fixed, or the model learns an invariance
the world does not have.

## Deployment

Latency is set by resolution and memory bandwidth, not parameter count alone.
Quantisation, batching and input size are the practical levers; re-evaluate
accuracy after each.
