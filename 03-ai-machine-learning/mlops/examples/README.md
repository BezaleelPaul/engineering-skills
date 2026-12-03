# Example: drift before accuracy

A feature's reference distribution is four equal quarters. Live traffic has moved:

```sh
python3 tools/drift.py psi --expected "0.25,0.25,0.25,0.25" \
  --actual "0.4,0.2,0.2,0.2"
# PSI 0.1040  monitor
```

No alert, but the input has shifted enough to watch. At 0.3 the verdict is `drift`
and the retrain is justified:

```sh
python3 tools/drift.py psi --expected "0.25,0.25,0.25,0.25" \
  --actual "0.7,0.1,0.1,0.1"
# PSI ...  drift
```

## Reading the number

PSI is a sum of per-bin contributions. A single wildly shifted bin can dominate;
printing the contributions (available with `--json`) tells you which segment
moved, which is what the retrain or the investigation needs.

## Counts versus proportions

Production histograms usually arrive as counts:

```sh
python3 tools/drift.py psi --expected "250,250,250,250" \
  --actual "400,200,200,200" --counts
```

The `--counts` flag normalises first. Comparing raw counts across different
traffic volumes is a common false alarm.
