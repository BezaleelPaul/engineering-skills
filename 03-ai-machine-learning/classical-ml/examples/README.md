# Example: a screening model

```sh
python3 tools/metrics.py report --tp 40 --fp 10 --fn 5 --tn 45
```

```
support 100  prevalence 0.4500
precision           0.8000
recall              0.8889
specificity         0.8182
f1                  0.8421
accuracy            0.8500
balanced accuracy   0.8535
mcc                 0.7035
```

Interpretation at two different cost assumptions:

- **FN costs 10× FP** (screening for a treatable condition): recall 0.889 is the
  headline; lowering the threshold would raise recall at the cost of precision,
  which is the correct trade.
- **FP costs 10× FN** (flagging accounts for manual review): precision 0.800 is
  the headline; raise the threshold until precision meets the review budget.

Same model, same matrix, different decision. The metric follows the cost, not the
other way round.

## The undefined case

```sh
python3 tools/metrics.py report --tp 0 --fp 0 --fn 5 --tn 5
# precision n/a
# recall 0.0000
```

No positive predictions means precision is undefined. Printing `0.0000` would
claim the model was wrong; it simply made no claim.
