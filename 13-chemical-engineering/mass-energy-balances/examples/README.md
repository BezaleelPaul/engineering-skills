# Example: recycle buys conversion, up to a limit

```sh
python3 tools/balances.py recycle --per-pass 0.6 --recycle 0.3
# overall conversion 0.8571  (reactor feed ×1.43)
```

60% per-pass with 30% recycle gives 85.7% overall. The reactor processes 1.43× the
fresh feed to achieve it.

```sh
python3 tools/balances.py recycle --per-pass 0.6 --recycle 0.5
# error: recycle fraction exceeds the unreacted fraction
```

50% recycle is impossible at 60% conversion: only 40% of the reactor feed is
unreacted, so there is not enough material to recycle. The constraint `X + r ≤ 1`
is a mass balance, not a convention.

## Mixing and splitting

```sh
python3 tools/balances.py mix --streams "100:0.2,50:0.5"
# total 150.0  fraction 0.3000
```

45 units of component in 150 units total — the mass-weighted average, not the
arithmetic mean of the two fractions.

## The purge

A loop with a 1% inert in the fresh feed and no purge accumulates the inert until
it dominates the recycle. The balance does not fail; the process does. The purge
rate is a design variable with an economic and a safety side.
