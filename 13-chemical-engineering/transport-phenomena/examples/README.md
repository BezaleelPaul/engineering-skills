# Example: a turbulent tube coefficient

```sh
python3 tools/transport.py heat --re 10000 --pr 7 --k 0.6 --d 0.05
# Nu 79.4  h 952.7 W/m2K
```

Fully turbulent water-like flow in a 50 mm tube. The Nusselt number is 79.4; with
`k = 0.6 W/mK` the coefficient is 953 W/m²K.

## The diameter trade

At the same Re, halving D doubles `h = Nu k / D` — but pressure drop rises with
`1/D^5`. Compact exchangers buy heat transfer with pumping power, and the
correlation alone does not show that; the flow calculation does.

## Laminar

At `Re = 1000`, Dittus-Boelter would still return a number, and it would be wrong.
Laminar tube flow uses the Graetz solution, and the coefficient depends on the
thermal entrance length. Choosing the correlation is part of the engineering.

## Mass analogue

The same arithmetic with `Sc` instead of `Pr` gives `Sh` and `kc`. That is why a
drying or absorption estimate can reuse the heat-transfer intuition — as long as
the Schmidt number and geometry are in range.
