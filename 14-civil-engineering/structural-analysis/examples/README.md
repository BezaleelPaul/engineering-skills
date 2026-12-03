# Example: point load versus UDL

```sh
python3 tools/beam.py point --load 10 --span 6 --ei 20000
# R 5.0  M 15.0  delta 0.0022
```

10 kN at midspan: 5 kN reactions, 15 kN·m moment, 2.2 mm deflection.

```sh
python3 tools/beam.py udl --w 10 --span 6 --ei 20000
# R 30.0  M 45.0  delta 0.0040
```

10 kN/m: 30 kN reactions, 45 kN·m, 4.0 mm. The UDL produces three times the moment
of the point load at the same "10" — a reminder that the load pattern, not the
headline number, governs.

## The span effect

Deflection scales with `L⁴`. Double the span from 3 to 6 m and the deflection rises
sixteen-fold for the same load and section. That is why long-span floors are
depth-limited before they are strength-limited.
