# Example: the limit, the duty, the exchanger

```sh
python3 tools/thermal.py carnot --th 800 --tc 300
# efficiency 62.5%
# COP heat 1.600  COP cool 0.600
```

No engine between 800 K and 300 K exceeds 62.5%. A measured 40% is 64% of the
limit, which is the meaningful comparison.

```sh
python3 tools/thermal.py heat --mass 2 --cp 4180 --dt 20
# Q 167200.0 J
```

Two kilograms of water raised 20 K absorbs 167.2 kJ.

```sh
python3 tools/thermal.py lmtd --thi 90 --tho 60 --tci 20 --tco 50 --flow counter
# LMTD 40.00 K  (counter)
```

With `U = 500 W/m²K` and a 10 kW duty, `A = 10000 / (500 × 40) = 0.5 m²`.

## Parallel instead

The same terminal temperatures in parallel flow give differences of 70 K and 10 K:

```
LMTD = (70 − 10) / ln(7) ≈ 30.8 K
```

The required area rises to 0.65 m² — 30% more hardware for the same duty. The
arrangement is not a detail.

## Efficiency versus effectiveness

A heat exchanger's effectiveness is `Q_actual / Q_max`. LMTD sizing assumes you
know the outlet temperatures; effectiveness-NTU works when you do not. Use the
method that matches the data you actually have.
