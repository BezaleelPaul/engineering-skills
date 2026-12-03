# Example: the region depends on Vds

```sh
python3 tools/device.py mos --vgs 2 --vth 0.5 --k 1e-3 --vds 1
# Id 1.000e-03 A  linear  gm 1.000e-03 S
```

`Vov = 1.5 V` and `Vds = 1 V`, so the channel is not pinched off yet: linear.

```sh
python3 tools/device.py mos --vgs 2 --vth 0.5 --k 1e-3 --vds 2
# Id 1.125e-03 A  saturation  gm 1.500e-03 S
```

Same gate bias, higher drain: saturation, with `Id = 0.5 × 1m × 1.5²` and
`gm = 1.5 mS`. A design that assumes saturation but sits at Vds = 1 V behaves as a
resistor and loses gain.

## The leakage floor

```sh
python3 tools/device.py subthreshold --n 1.3
# subthreshold swing 76.9 mV/decade
```

At 0.77 V and 77 mV/decade, an ideal device spans ten decades. Reduce Vth to gain
speed and the off-current rises by an order of magnitude per 77 mV — which is the
trade that ended simple voltage scaling.
