# Example: spontaneity and its temperature dependence

```sh
python3 tools/thermo.py gibbs --h -100 --s 0.2 --t 298
# delta G  -159.6 kJ/mol at 298 K
# spontaneous
```

```sh
python3 tools/thermo.py keq --dg -20 --t 298
# K = 3.2e+03 (favours products)
```

```sh
python3 tools/thermo.py vantoff --k1 1e-3 --h 50 --t1 298 --t2 350
# increases with temperature
```

## Reading the signs

With ΔH = −100 kJ/mol and ΔS = +0.2 kJ/(mol·K), both terms favour the products at
298 K. At 600 K, `TΔS` grows to 120 kJ/mol, so ΔG becomes −220 kJ/mol — more
favourable. If ΔS were negative (order-creating), the same increase in T would
eventually reverse the direction, and the operating window would be bounded.

## The caveat

None of this says the reaction is fast, safe, or selective. It only says the
equilibrium position lies toward products.
