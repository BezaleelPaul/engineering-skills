# Fundamentals

## Rate law

```
−r_A = k C_A^n
```

`k` follows Arrhenius: `k = A e^(−Ea/RT)`. The order `n` comes from data, not from
the stoichiometry.

## Design equations

```
CSTR:  V = F_A0 X / (−r_A)
PFR:   V = ∫ F_A0 dX / (−r_A)
```

For first order, constant density:

```
CSTR:  V = Q X / (k(1−X))
PFR:   V = −(Q/k) ln(1−X)
```

## Damkohler number

```
Da = k τ
```

Dimensionless reactor size. CSTR conversion `Da/(1+Da)`; PFR `1−e^(−Da)`. The
curves diverge at high conversion.

## Reactor choice

| Reactor | Strength | Limit |
|---|---|---|
| CSTR | temperature control, continuous solids | large volume at high conversion |
| PFR | volume efficiency | hot spots, sensitive to kinetics |
| batch | flexibility, small volume | labour, cycle time |

## Selectivity

When multiple reactions compete, the reactor type changes the product distribution.
A CSTR holds a low reactant concentration; a PFR has a gradient. The right choice is
set by the network, not only by volume.

## Heat

Exothermic reactions need the heat removal area at least equal to the generation.
A small reactor with poor cooling is a runaway waiting for a disturbance.

## Residence time distribution

Real reactors sit between CSTR and PFR. Tracer tests measure the RTD; bypass and dead
zones explain "conversion lower than predicted".

## Catalysis

External and internal mass transfer can limit the apparent rate. The observed rate
is the slowest step, and the kinetics measured in a lab may not transfer directly.
