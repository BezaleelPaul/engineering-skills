# Fundamentals

## Bandgap

The energy gap between valence and conduction bands sets the intrinsic carrier
concentration and the photon energy a material can absorb or emit.

| Material | Eg (eV, 300 K) |
|---|---|
| Si | 1.12 |
| Ge | 0.66 |
| GaAs | 1.42 |
| SiC (4H) | 3.26 |
| GaN | 3.4 |

Wider bandgap means lower intrinsic carriers, higher breakdown field and higher
operating temperature.

## Intrinsic concentration

```
ni² = Nc Nv exp(−Eg/kT)
```

`ni` is about `1e10 cm⁻³` for silicon at 300 K and rises steeply with temperature —
roughly doubling every 8–10 K near room temperature.

## Doping and mass action

```
n·p = ni²
```

For `Nd ≫ ni` (n-type), `n ≈ Nd` and `p ≈ ni²/Nd`. The minority carrier
concentration is tiny but sets leakage and lifetime behaviour.

## Conductivity and resistivity

```
σ = q(n μn + p μp)
ρ = 1/σ
```

Mobility falls with doping and temperature; using a bulk value at high doping
underestimates resistivity.

## Junction depletion width

```
W = √( (2 ε Vbi / q) (1/Na + 1/Nd) )
xn = W Nd/(Na+Nd),  xp = W Na/(Na+Nd)
```

The lightly doped side takes most of the depletion. Capacitance is `C = εA/W`, so
doping and bias control the device's speed and voltage rating.

## Crystal growth and defects

Czochralski growth, epitaxy and implantation each introduce different defects:
vacancies, dislocations, stacking faults and contamination. Defects act as
recombination centres and leakage paths.

## Wide-bandgap trade-offs

SiC and GaN tolerate higher field and temperature, but need careful gate drive,
have lower mobility in some directions, and cost more. The choice is a system
trade, not a material ranking.
