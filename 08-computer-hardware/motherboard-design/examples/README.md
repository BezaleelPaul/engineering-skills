# Example: phases and rails

```sh
python3 tools/board.py vrm --volts 1.0 --load 120 --phases 6 \
  --per-phase 30 --efficiency 0.9
# 20.0 A/phase  margin 10.0 A  OK
```

Six phases share 120 A: 20 A each against a 30 A rating, a third of margin. At
180 A the same board would run 30 A per phase and the margin is gone.

```sh
python3 tools/board.py rails --rails "3.3:2,5:3,12:10"
# total 141.6 W over 3 rails
```

The 12 V rail carries 120 of the 141.6 W. The input connector, bulk capacitors and
trace widths follow that number, not the average.

## The transient is the design

A rail that holds 1.0 V at 120 A steady can still droop 80 mV on a 60 A step if the
PDN impedance is too high at the step's frequency. The average current sizes the
VRM; the step sizes the capacitors. Both are required, and neither substitutes for
the other.
