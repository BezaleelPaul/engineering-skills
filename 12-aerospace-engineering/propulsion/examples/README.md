# Example: thrust, fuel and the cycle ceiling

```sh
python3 tools/propulsion.py thrust --mdot 50 --ve 600 --v0 250
# thrust 17500 N  eta_p 58.82%
```

Fifty kilograms per second accelerating from 250 to 600 m/s produces 17.5 kN. The
propulsive efficiency is 59%: the exhaust still carries most of the kinetic energy,
which is why high-bypass engines exist.

```sh
python3 tools/propulsion.py brayton --pressure-ratio 20
# ideal efficiency 57.51%
```

The ideal cycle at a pressure ratio of 20 converts 57.5% of the heat to work. A real
engine is lower; the difference is component efficiency.

```sh
python3 tools/propulsion.py tsfc --thrust 20000 --fuel-flow 0.5
# TSFC 25.0 g/(kN s)
```

25 grams of fuel per kilonewton-second. At 20 kN for an hour that is 1.8 tonnes —
the number the mission is actually about.

## The comparison

An engine with more thrust and worse TSFC can burn more fuel over the mission. The
design point is the mission, not the test cell.
