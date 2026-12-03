# Fundamentals

## Reynolds number

```
Re = ρ v D / μ
```

| Regime | Re |
|---|---|
| laminar | < 2300 |
| transitional | 2300–4000 |
| turbulent | > 4000 |

Everything downstream depends on this number.

## Friction factor

Laminar, exact:

```
f = 64 / Re
```

Turbulent, Colebrook implicit; Swamee-Jain explicit approximation:

```
f = 0.25 / [log10(ε/(3.7D) + 5.74/Re^0.9)]²
```

Within about 1% of Colebrook for 5000 < Re < 1e8 and 1e-6 < ε/D < 1e-2.

## Darcy-Weisbach

```
Δp = f (L/D) (ρ v² / 2)
h_f = Δp / (ρ g)
```

The velocity is squared: doubling flow quadruples the friction loss.

## Minor losses

```
Δp_minor = ΣK (ρ v² / 2)
```

Each fitting, valve, bend and entrance has a `K`. In a short line they can exceed
the straight-pipe loss, which is why "we only have two metres of pipe" is not an
argument.

## Pump power

```
P_hydraulic = Q Δp
P_shaft = Q Δp / η
```

The duty point is where the pump curve meets the system curve; both change as the
valve moves.

## NPSH

```
NPSHa = (p_atm − p_vap)/(ρ g) + z − h_f
```

If `NPSHa < NPSHr`, the pump cavitates: noise, erosion and lost head. Temperature
matters because `p_vap` rises quickly with it.

## Non-circular ducts

Use the hydraulic diameter:

```
D_h = 4A / P
```

with wetted perimeter `P`, then the same correlations.
