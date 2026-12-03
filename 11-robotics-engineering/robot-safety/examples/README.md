# Example: one level short

A robot cell where a person can reach the hazard during normal operation and
cannot avoid it:

```sh
python3 tools/pl.py risk --severity S2 --frequency F2 --avoidance P2
# required PL e
```

Proposed architecture: Category 3, MTTFd medium, DCavg medium.

```sh
python3 tools/pl.py check --required e --category 3 --mttfd medium --dcavg medium
# required e  achieved d  GAP of 1 level(s)
```

## Closing the gap

Options, in order of preference:

- Category 4 with high diagnostics (redundant, monitored channels).
- Better components, moving MTTFd from medium to high — but Cat 3 at high DCavg
  still gives e, so the diagnostics are the lever.
- Reduce exposure (F1) or make avoidance possible (P1) by redesigning the cell.

The last option is the best engineering: change the risk, not the circuit.

## Validation

A gap closed on paper is not closed. Test the stop under normal power, loss of
power, a welded contact and a disconnected sensor. The function is only as good
as its worst injected fault.
