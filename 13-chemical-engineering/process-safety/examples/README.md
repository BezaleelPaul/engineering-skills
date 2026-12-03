# Example: a gap of ten

```sh
python3 tools/psafety.py lopa --initiating 0.1 --ipf "0.01,0.1" --target 1e-5
# mitigated 1.00e-04  target 1.00e-05  GAP ×10
```

An initiating frequency of 0.1/year with two protection layers at PFD 0.01 and 0.1
leaves `1e-4/year` against a `1e-5/year` target. The gap is a factor of ten, and it
needs a real answer: another independent layer, a lower initiating frequency, or a
process change.

```sh
python3 tools/psafety.py sil --pfd 0.005
# SIL2  PFD 5.0e-03  RRF 1:200
```

The layer has to demonstrate SIL2, which means a proof-test interval and diagnostics
consistent with a PFD of 5×10⁻³ — not a label on a drawing.

## The false layer

Two transmitters on one impulse line are one measurement, not two independent
layers. Counting them twice closes a gap on paper and leaves it open in the plant.
That is why the arithmetic is the easy half.
