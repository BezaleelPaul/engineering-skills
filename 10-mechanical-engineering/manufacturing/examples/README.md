# Example: two stack-ups, one spec

```sh
python3 tools/stack.py check --nominal 10,5,2 --tol 0.1,0.05,0.02 \
  --spec-min 16.8 --spec-max 17.2
# nominal 17.0000  worst ±0.1700  RSS ±0.1136
# worst case [16.8300, 17.1700]
# statistical [16.8864, 17.1136]
# worst fits True  RSS fits True
```

Both methods pass. Now widen each tolerance to 0.10:

```sh
python3 tools/stack.py check --nominal 10,5,2 --tol 0.1,0.1,0.1 \
  --spec-min 16.8 --spec-max 17.2
# worst case [16.7000, 17.3000]  -> worst fits False
# statistical [16.8268, 17.1732] -> RSS fits True
```

## What the disagreement means

Worst case says some assemblies will be out of spec. RSS says most will not. Both
are true: the RSS result is a distribution, and the parts in its tails still fail.
If the process is not capable and inspected, the production line will find the
tail — usually at the customer.

## The decision

- Tighten the one dimension that drives the stack.
- Change the datum so the tolerance is not additive.
- Accept RSS and add 100% inspection of the critical dimension.
- Add an adjustment feature.

"Assume RSS" without one of those is how a prototype passes and a batch does not.

## A DFM example with a number

A 2 mm internal corner needs a 2 mm cutter, which is slow and deflects. A 3 mm
radius allows a 6 mm cutter: fewer passes, less deflection, lower cost. If the
corner is not functional, the radius is free performance.
