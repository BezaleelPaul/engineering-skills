# Example: 300 MPa is not a safe stress

```sh
python3 tools/ceramic.py pf --stress 300 --sigma0 400 --m 10
# Pf 0.0548  reliability 0.9452
```

A 5.5% failure probability is not acceptable for most products. For 99%
reliability:

```sh
python3 tools/ceramic.py strength --reliability 0.99 --sigma0 400 --m 10
# required stress 311.3 for R=0.990
```

The allowable is only 11 MPa higher than the 300 MPa stress, because `m = 10` is
steep. A small overload moves `Pf` quickly — the opposite of the intuition from
ductile metals with a yield plateau.

## Thermal shock

```sh
python3 tools/ceramic.py thermal-shock --strength 300e6 --poisson 0.22 \
  --e 300e9 --alpha 8e-6
# thermal shock parameter 97.5 K
```

A quench of 150 K exceeds it. The part can be strong in a slow bend test and still
crack on cool-down, which is why thermal shock is checked separately.

## The size correction

A 100 cm³ part made from a 1 cm³ test specimen at `m = 10` must be derated by
`(1/100)^(1/10) ≈ 0.63`. The same material, the same stress, a much lower
allowable — not because the material changed, but because the volume did.
