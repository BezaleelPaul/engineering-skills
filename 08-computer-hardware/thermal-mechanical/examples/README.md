# Example: over the limit before margin

```sh
python3 tools/thermal.py junction --power 50 --ambient 30 --r-jc 0.5 \
  --r-cs 0.2 --r-sa 1.0
# Tj 115.0 C  (rise 85.0 K, R total 1.70 K/W)
```

A 50 W part with a 1.0 K/W sink at 30 °C ambient reaches 115 °C. If the junction
limit is 105 °C, the design fails at nominal ambient, before any hot-day margin.

```sh
python3 tools/thermal.py required --power 50 --ambient 30 --tj-max 100 \
  --r-jc 0.5 --r-cs 0.2
# max heat-sink R 0.70 K/W
```

To hold 100 °C the sink must be at most 0.7 K/W — 30% better than the one assumed.
If the enclosure airflow cannot support that, no bigger sink in the same air will
help; the power or the package has to change.

## The budget view

| Term | K/W | Share |
|---|---|---|
| junction→case | 0.5 | 29% |
| case→sink | 0.2 | 12% |
| sink→ambient | 1.0 | 59% |

The sink dominates, which is why airflow is the first lever. A poor interface can
also dominate if it is thick or dry; the 0.2 K/W is an assumption to verify with
the mounting force.
