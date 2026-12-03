# Example: 50 mm line, 2 m/s

```sh
python3 tools/pipe.py re --density 1000 --velocity 2 --diameter 0.05 \
  --viscosity 0.001
# Re 100000.0  turbulent

python3 tools/pipe.py friction --re 100000 --roughness 0.000045 --diameter 0.05
# f 0.0180  turbulent

python3 tools/pipe.py drop --friction 0.018 --length 10 --diameter 0.05 \
  --density 1000 --velocity 2
# pressure drop 7200.0 Pa  head 0.734 m
```

```sh
python3 tools/pipe.py power --flow 0.004 --drop 18000 --efficiency 0.7
# hydraulic 72.0 W  shaft 102.9 W
```

## The square law

At 2 m/s the 10 m line loses 7.2 kPa. At 4 m/s it loses 28.8 kPa, and at 8 m/s,
115 kPa. Since pump power is `Q Δp` and both grow, the shaft power grows with the
cube of velocity for a fixed diameter.

That is why the answer to "the flow is too low" is usually a larger pipe, not a
larger pump. The pipe changes the system curve; the pump only moves along it.

## Fittings

A short line with six elbows (`K ≈ 0.3` each) at 2 m/s adds
`6 × 0.3 × 2000 = 3600 Pa` — half the straight-pipe loss again. Ignoring them is
the most common reason a predicted flow is not achieved.

## Cavitation

At 60 °C, water's vapour pressure is about 20 kPa. A suction lift plus filter
loss can consume the available NPSH quickly; the pump then sounds like gravel and
loses head. The margin is a design input, not a commissioning adjustment.
