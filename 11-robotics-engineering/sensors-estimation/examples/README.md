# Example: equal trust and precise measurement

```sh
python3 tools/kalman.py update --mean 0 --var 1 --z 2 --r 1
# gain 0.5000, mean 1.0000, var 0.5000
```

```sh
python3 tools/kalman.py update --mean 0 --var 1 --z 2 --r 0.01
# gain ≈ 0.99, mean ≈ 1.98
```

Equal uncertainty averages the two. A precise sensor dominates. The numbers are
simple; the engineering is in choosing 1 and 0.01 from data.

## Repeated fusion

```sh
python3 tools/kalman.py run --mean 0 --var 1 --z 1,1.1,0.9 --r 0.5
# variance falls below the single-measurement value
```

More measurements reduce uncertainty, but only if they are independent. A biased
sensor repeated ten times is still biased.
