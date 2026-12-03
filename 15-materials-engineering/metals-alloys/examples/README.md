# Example: carbon equivalent decides the procedure

```sh
python3 tools/alloy.py ce --c 0.2 --mn 1.0
# CE 0.367  readily weldable
```

```sh
python3 tools/alloy.py ce --c 0.35 --mn 1.5
# CE ...  preheat and qualified procedure
```

The second steel is stronger and needs preheat. Both facts come from the same
composition; choosing "the stronger one" without the joining consequence is how a
fabrication cracks in the shop.

## Mixture density

```sh
python3 tools/alloy.py mix --phase "0.7:7.8,0.3:2.7"
# density 6.270 g/cm3
```

A 70/30 mixture of steel-density and aluminium-density phases. The rule of
mixtures is accurate for a pore-free composite; porosity lowers density and
strength together, so a measured density below the prediction is a process flag.

## What the number does not include

Thickness, joint restraint, hydrogen content and ambient humidity. Two plates with
the same CE can behave differently at 6 mm and 60 mm. The formula screens; the
procedure qualifies.
