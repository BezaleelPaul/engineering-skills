# Fundamentals

## Regions

```
Vov = Vgs − Vth
```

| Condition | Region |
|---|---|
| Vov ≤ 0 | cutoff |
| 0 < Vds < Vov | linear (triode) |
| Vds ≥ Vov | saturation |

## Square law

```
linear:      Id = k (Vov Vds − Vds²/2)
saturation:  Id = ½ k Vov² (1 + λ Vds)
```

`k` includes mobility, oxide capacitance and geometry. Channel-length modulation
`λ` gives the finite output slope.

## Transconductance

```
linear:      gm = k Vds
saturation:  gm = k Vov
```

Gain, bandwidth and noise all follow from gm and the bias current.

## Subthreshold

Below Vth the current is exponential:

```
S = n (kT/q) ln10
```

About 60 mV/decade at 300 K for n = 1; real devices are 70–100. That sets the
minimum supply that can turn a device off by many decades.

## Body effect

Source-bias raises Vth:

```
Vth = Vth0 + γ(√(2φF + Vsb) − √(2φF))
```

Stacked devices are slower for the same gate voltage.

## Short-channel effects

Velocity saturation, DIBL, gate leakage and Vth roll-off. The square law
underestimates current and ignores leakage; compact models (BSIM) handle them.

## Leakage

Subthreshold, gate oxide tunnelling and junction leakage. Static power is a first
order design constraint at small nodes.

## Temperature

Vth falls (roughly −2 mV/K) and leakage rises steeply; a design that works cold can
fail hot from leakage and a design that works hot can be slow cold.
