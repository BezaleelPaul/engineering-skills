# Example: 4 m beam, 2 kN central load

```sh
python3 tools/beam.py point --span 4 --load 2000 --e 210e9 --i 8e-6 --c 0.1
```

```
reaction           1000 N
max moment         2000 N m
max deflection     1.5873 mm (L/2520)
bending stress     25.0000 MPa
```

Interpretation:

- Reactions are 1 kN each and sum to the 2 kN load.
- Bending stress is 25 MPa, well below a 250 MPa yield with a factor of 2.
- Deflection is 1.59 mm, or L/2520 — far inside a typical L/250 limit.

Double the span and deflection becomes 8× larger (12.7 mm). Strength still looks
fine, but the beam visibly sags: deflection governs.

## Sizing to a deflection limit

```sh
python3 tools/beam.py required --span 4 --load 2000 --e 210e9 --deflection 0.005
# required I 1.27e-05 m^4
# limit ratio L/800
```

Pick a section with at least that `I`; then re-check stress with its `c`.
