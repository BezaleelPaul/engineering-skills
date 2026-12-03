# Example: the price of perfect mixing

```sh
python3 tools/reactor.py volume --flow 1 --k 0.5 --conversion 0.9
# CSTR 18.000  PFR 4.605  (CSTR/PFR 3.91)
```

For first-order kinetics at 90% conversion, the CSTR needs almost four times the
volume of the PFR. The CSTR's outlet concentration is the reactor concentration, so
the rate is low for the whole volume.

```sh
python3 tools/reactor.py conversion --damkohler 2 --type pfr
# conversion 0.8647  (pfr)
```

At `Da = 2`, a PFR reaches 86.5%; a CSTR reaches 66.7%. Same dimensionless size,
different result — the design equation, not the equipment.

## Why a CSTR still exists

Temperature control, continuous solids handling and selectivity can outweigh the
volume penalty. A CSTR at 90% uses four times the volume and is often easier to cool
than a PFR with a hot spot. The right answer depends on which constraint binds.
