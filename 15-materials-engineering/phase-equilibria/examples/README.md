# Example: lever rule and eutectic position

```sh
python3 tools/lever.py lever --alloy 30 --alpha 10 --beta 60
# alpha (10)  60.0%
# beta  (60)  40.0%
```

The alloy sits closer to the alpha boundary, so alpha is the majority phase — the
fraction is proportional to the distance to the *other* boundary.

```sh
python3 tools/lever.py eutectic --alloy 30 --eutectic 40
# 30 vs eutectic 40: hypoeutectic
```

## What changes with cooling rate

At equilibrium, a hypoeutectic alloy gives primary alpha plus eutectic. Under
fast cooling the same alloy can retain a supersaturated solid solution or form
non-equilibrium phases; the lever rule then overstates the equilibrium phases.
Read the CCT diagram before promising a microstructure.

## Consistency check

`fα + fβ = 1` always. If a calculation gives 1.2, the tie line was read at the
wrong temperature or the alloy is outside the two-phase region.
