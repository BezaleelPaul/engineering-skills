# Example: three-term budget

```sh
python3 tools/uncertainty.py combine --value 5 --u 0.1,0.2,0.05
# components            3
# standard uncertainty  0.229129
# expanded (k=2)       0.458258
# relative              4.5826% of 5
```

The components are 0.10 (repeatability), 0.20 (instrument accuracy) and 0.05
(resolution). RSS gives 0.229; expanded at k=2 gives 0.458.

If the tolerance is ±0.5 in units, the measurement is just able to decide it
(0.458 < 0.5). If the tolerance is ±1% (0.05), it cannot: 0.458 ≫ 0.05. The
honest answer is "inconclusive with this instrument", not "pass".

## Rectangular contribution

```sh
python3 tools/uncertainty.py combine --value 10 --rect 0.3 --u 0.1
# standard = sqrt(0.1² + (0.3/√3)²) ≈ 0.2
```

A 0.3 bound from a rectangular distribution contributes less than 0.3 because it
is a bound, not a standard deviation.
