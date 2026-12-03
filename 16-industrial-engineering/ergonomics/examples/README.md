# Example: the geometry is the load

```sh
python3 tools/ergonomics.py lift --load 20 --h 25 --v 75 --d 25 --a 0
# RWL 23.00 kg  LI 0.870  within limit
```

A 20 kg lift close to the body, at knuckle height, with no twist: within the
recommended limit.

```sh
python3 tools/ergonomics.py lift --load 20 --h 50 --v 75 --d 25 --a 0
# RWL 11.50 kg  LI 1.739  EXCEEDS LIMIT
```

Same load, same height, twice the reach. The horizontal multiplier halves, and the
task moves from acceptable to high risk. The fix is to bring the work closer — a
table, a shelf, a conveyor — not to train the worker to lift better.

## What the index does not capture

Frequency over a shift, carrying distance, one-handed lifts, team lifting and
slippery footing all change the risk. The equation is a screening tool for the
two-handed symmetric lift; a full assessment uses it with the standard's extensions
and the worker's experience.
