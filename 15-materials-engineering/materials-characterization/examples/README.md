# Example: index a copper (111) peak

```sh
python3 tools/xrd.py cubic --a 3.615 --hkl 111 --wavelength 1.5406
# d-spacing  2.087121 A
# 2-theta    43.3169 deg
```

A measured peak at 43.3° is consistent with FCC copper's (111) plane. Note what
this does and does not prove: it is consistent with copper, not proof of a pure
single phase.

## From a measured angle to d

```sh
python3 tools/xrd.py bragg --wavelength 1.5406 --two-theta 50.4
# d-spacing 1.809 A
```

## What the number cannot tell you

A shift of 0.2° can be residual strain, sample displacement, or a different
composition. The geometry gives the d-spacing; assigning the cause needs a second
measurement (e.g. a strain-free reference or a different radiation).
