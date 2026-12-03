# Example: steel from moment, and its limit

```sh
python3 tools/design.py combo --dead 10 --live 5
# ULS 22.0  SLS 15.0
```

1.4D + 1.6L: 22 kN/m² ultimate, 15 service. The two numbers serve different checks.

```sh
python3 tools/design.py rc --moment 150 --b 300 --d 500 --fck 30 --fy 500
# K 0.0667  z 475 mm  As 726 mm2
```

150 kN·m on 300 × 500 mm at 30/500 needs about 726 mm² — three 20 mm bars, plus
minimum steel, shear links and cover.

At 600 kN·m, `K` exceeds 0.167 and the tool flags compression steel. Adding tension
bars alone would produce a section that cannot develop the moment, which is a
design error that a rebar schedule hides.

## What the arithmetic omits

Shear, deflection, crack width, anchorage and fire. The bending steel is one line of
the design, and the one most easily checked — which is why it is the teaching
example, not the whole method.
