# Example: doping, resistivity and a junction

```sh
python3 tools/semi.py carriers --ni 1e10 --doping 1e16 --type n
# n 1.000e+16  p 1.000e+04  (electrons)
```

```sh
python3 tools/semi.py resistivity --n 1e16 --p 1e4 --mu-n 1350 --mu-p 480
# resistivity 0.4624 ohm cm  (sigma 2.1625e+00 S/cm)
```

The electrons dominate: the hole term `p·μp` is six orders of magnitude smaller.
That is why n-type resistivity is set by donor concentration almost alone.

```sh
python3 tools/semi.py depletion --na 1e16 --nd 1e16 --vbi 0.7
# depletion width 0.4255 um
```

## Scaling with doping

| Doping (cm⁻³) | W (µm) |
|---|---|
| 1e15 | 1.35 |
| 1e16 | 0.43 |
| 1e17 | 0.135 |

Ten times the doping gives about a third of the width, so three times the
capacitance per area. A fast, low-voltage device wants thin junctions; a
high-voltage device wants the opposite, which is why doping is a system decision.

## Temperature

At 150 °C, silicon's `ni` is roughly three orders of magnitude above its 300 K
value. The minority carrier concentration rises and leakage grows accordingly. A
design that ignores this passes on the bench and fails in the enclosure.
