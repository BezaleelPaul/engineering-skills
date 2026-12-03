# Example: thirteen times the variance

```sh
python3 tools/supply.py bullwhip --lead 2 --review 1
# variance amplification 13.00x  (L/T 2.00)
```

Retail demand varies by `σ`. The next tier's orders vary by `√13 ≈ 3.6 σ`. Shorten
the lead time to one period:

```sh
python3 tools/supply.py bullwhip --lead 1 --review 1
# variance amplification 5.00x
```

Still amplified, but a factor of 2.6 better for one period of lead time. That is
the leverage: the arithmetic is unforgiving, and it is on the design side.

```sh
python3 tools/supply.py abc --values "100,50,30,10,5,5"
# A 2  B 2  C 2
```

Two items carry 75% of value. They get frequent review and tight control; the two
C items can be ordered in bulk with a simple rule.

## What the model assumes

Order-up-to with known demand variance, a fixed lead time and no capacity
constraint. Real chains have promotions, rationing and capacity limits; the
amplification changes in size but not in sign. The mechanism is the design.
