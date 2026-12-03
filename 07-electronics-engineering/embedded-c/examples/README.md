# Example: the overflow at the peak

A normalised audio sample in Q1.15:

```sh
python3 tools/fixed.py q --value 1.5 --int-bits 1 --frac-bits 15
# raw 49152  back 1.500000  error +0.00e+00
# resolution 3.052e-05  range [-2.000000, 1.999969]
```

The format holds the sample. Now sum two of them:

```sh
python3 tools/fixed.py add --a 1.5 --b 1.0 --int-bits 1 --frac-bits 15
# error: 2.5 overflows Q1.15
```

Both inputs are legal; the sum is not. In C this is silent wrap (or undefined
behaviour for signed), and it happens at the loudest moment of the test, not the
start.

## The fix, explicitly

- Saturate: clamp to 1.99997 and log the event.
- Widen: accumulate in Q3.15 or int32 and scale back once.
- Re-scale: use Q1.14 if the extra fractional bit is not needed.

The choice is a specification decision. What is not acceptable is discovering it
from a customer.

## Quantisation

`0.1` in Q1.15 is not exactly 0.1:

```sh
python3 tools/fixed.py q --value 0.1 --int-bits 1 --frac-bits 15
# error ≈ 1.5e-06, bounded by half the resolution
```

That bound is what makes fixed point predictable — and why a control loop tuned in
float may behave differently after conversion.
