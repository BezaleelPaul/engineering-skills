# Example: stem geometry and a near-miss box

```sh
python3 tools/vision.py conv --input 224 --kernel 7 --stride 2 --padding 3
# output 112  (effective kernel 7)
```

```sh
python3 tools/vision.py conv --input 224 --kernel 3 --stride 1 --padding 1 \
  --channels 3 --filters 64
# output 224  (effective kernel 3)
# parameters 1792
```

Two layers, very different jobs: the 7×7 stride-2 stem halves the resolution for
1.8K parameters; the 3×3 "same" layer preserves it.

## A box that fails the metric

```sh
python3 tools/vision.py iou --a 0,0,10,10 --b 5,0,15,10
# IoU 0.3333
```

Half the area of each box overlaps, but the union is three times one box. At an
IoU threshold of 0.5 this is a false negative. "The box is close" is a human
judgement; IoU is the specification.

## Receptive field caution

A stack of 3×3 convolutions grows the receptive field by 2 per layer (without
stride). Ten layers see 21 pixels — enough for a face, not for a road. Tiling or
downsampling is the answer, not more layers of the same size.
