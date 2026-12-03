# Example: a 12-branch pricing function

Before:

```sh
python3 tools/complexity.py scan billing --max 10
# billing/pricing.py:14: price -> complexity 12 > 10
```

The branches encode four tiers × three customer types. Replace the chain with a
table:

```python
TIERS = [
    (lambda units: units < 10,  {"retail": 5.0, "smb": 4.5, "ent": 4.0}),
    (lambda units: units < 100, {"retail": 4.5, "smb": 4.0, "ent": 3.5}),
    (lambda units: True,        {"retail": 4.0, "smb": 3.5, "ent": 3.0}),
]

def price(units, customer):
    rate = next(rates[customer] for predicate, rates in TIERS if predicate(units))
    return units * rate
```

After:

```sh
python3 tools/complexity.py scan billing --max 10
# scanned 1 file(s); 0 finding(s)
```

Complexity moved from code into data. Each row now gets one test; the table is
the specification.

## What not to do

Adding `AbstractPricingStrategyFactory` for these three rows would add four
concepts and remove one branch. That is a net loss; the test suite would grow
faster than the domain.
