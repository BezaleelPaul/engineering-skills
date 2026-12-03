# Fundamentals

## First law

```
Q − W = ΔU
```

For a steady-flow device, `Q − W = ṁ (h₂ − h₁)`; for a solid, `Q = m cp ΔT`.

## Second law and Carnot

```
η_carnot = 1 − Tc/Th
```

Temperatures must be absolute. No engine between the same reservoirs can exceed
it; a real engine is judged by the fraction of Carnot it achieves.

## Heat pump and refrigerator

```
COP_heat = Th / (Th − Tc)
COP_cool = Tc / (Th − Tc)
```

The same cycle, counted at different ends. Quoting "COP 4" without the reservoir
temperatures is meaningless.

## Heat exchangers

```
Q = U A LMTD
LMTD = (ΔT₁ − ΔT₂) / ln(ΔT₁/ΔT₂)
```

Counterflow has a larger LMTD than parallel flow for the same terminal
temperatures, which is why it needs less area. When the terminal differences are
equal, LMTD equals that value.

## Heat transfer modes

| Mode | Relation | Driver |
|---|---|---|
| conduction | `q = k A ΔT / L` | temperature gradient |
| convection | `q = h A ΔT` | fluid motion |
| radiation | `q = ε σ A (T₁⁴ − T₂⁴)` | absolute temperature |

Radiation is negligible at low temperature and dominant at high temperature — the
fourth power is why.

## Irreversibility

Pressure drop, finite temperature differences, friction and mixing all destroy
available work. The gap between real and Carnot performance is the sum of those
losses, not a mysterious "inefficiency".

## Fouling

`1/U_fouled = 1/U_clean + R_f`. A thin fouling layer can dominate the overall
resistance, which is why measured `U` degrades over time.
