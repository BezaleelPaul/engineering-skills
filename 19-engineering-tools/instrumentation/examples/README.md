# Example: is this meter good enough?

```sh
python3 tools/instrument_spec.py error --reading 4.98 --range 10 \
    --accuracy 0.05 --counts 3 --resolution 0.01 --tolerance 1
# accuracy term      0.00249
# counts term        0.03
# quantisation term  0.00288675
# total error        0.0302413 (0.6073% of reading)
# tolerance 1% -> PASS
```

The counts term is 12× the accuracy term. On a 5 V range with 0.001 V
resolution, counts would be 0.003 and the total would fall to ~0.0041 — the range
choice, not the digit count, is the lever.

## When the meter cannot decide

```sh
python3 tools/instrument_spec.py error --reading 4.98 --range 10 \
    --accuracy 0.05 --counts 3 --resolution 0.01 --tolerance 0.1
# total error 0.0302413 (0.6073% of reading)
# tolerance 0.1% -> FAIL
# exit 1
```

The reading may well be within 0.1%, but this instrument cannot prove it. The
correct output is "insufficient measurement", not a guess.
