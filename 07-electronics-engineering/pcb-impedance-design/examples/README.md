# Example: why 1.6 mm FR-4 cannot do 50 Ω easily

```sh
python3 tools/impedance.py width --kind microstrip --target 50 --h 1.6 --t 0.035 --er 4.3
# width 2.985 mm
```

For a 4-layer stackup with a 0.2 mm dielectric to the plane:

```sh
python3 tools/impedance.py width --kind microstrip --target 50 --h 0.2 --t 0.035 --er 4.3
# width 0.372 mm
```

The second geometry is routable; the first is not. The stackup decision, not the
router, determines whether the board can hit 50 Ω.

## Differential pair sanity check

Two 0.2 mm traces with ~0.2 mm gap on a 0.2 mm dielectric are in the 90–100 Ω
differential range for typical FR-4. Confirm with the fabricator's solver and a
coupon before committing the layout.
