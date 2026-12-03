# Example: ten times the diameter

```sh
python3 tools/scaleup.py impeller --d1 0.1 --d2 1 --n1 10 --mode power
# n2 2.154  speed ratio 0.2154  power ratio 1000  (power)
```

Constant power per volume over a 1000× volume increase: the impeller slows to 0.215×
and the power rises 1000×. The mixing intensity is preserved; the motor and the
cooling system are not.

```sh
python3 tools/scaleup.py impeller --d1 0.1 --d2 1 --n1 10 --mode tip
# n2 1  speed ratio 0.1  power ratio 100  (tip)
```

Constant tip speed: the impeller slows to 0.1×, power rises only 100×, and the shear
at the tip is preserved. The bulk mixing time may rise, which is the trade.

## What neither rule fixes

Heat transfer area per volume falls as `1/R`. At ten times the diameter there is
one tenth the area per unit volume, so a pilot that needed a jacket may need an
external loop or a different reactor. That is the phenomenon to pilot, not the
whole flowsheet.
