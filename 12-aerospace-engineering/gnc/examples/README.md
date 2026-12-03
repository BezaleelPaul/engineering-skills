# Example: the guidance command and the lead

```sh
python3 tools/gnc.py pn --n 4 --closing 500 --los-rate 0.01
# acceleration 20.00 m/s2
```

Navigation constant 4, closing at 500 m/s, line-of-sight rate 0.01 rad/s: 20 m/s²
of lateral demand. A vehicle limited to 15 m/s² misses with this geometry, and a
larger gain makes it saturate sooner, not later.

```sh
python3 tools/gnc.py lead --v-target 200 --v-missile 600
# lead angle 19.47 deg
```

A 200 m/s target against a 600 m/s missile needs a 19.5° lead. Aiming at where the
target is now produces a tail chase and a miss.

## The separation that matters

Navigation tells you where you are; guidance says where to go; control makes the
vehicle do it. Mixing the three in one gain is how a loop oscillates: the guidance
gain tries to correct a navigation error the filter has not settled.
