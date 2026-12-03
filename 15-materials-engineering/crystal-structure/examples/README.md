# Example: copper and iron

```sh
python3 tools/lattice.py analyse --structure fcc --radius 0.128 --weight 63.55
# lattice parameter  0.3620 nm
# atoms per cell     4
# coordination       12
# packing factor     0.7405
# density            8.895 g/cm^3
```

```sh
python3 tools/lattice.py analyse --structure bcc --radius 0.124 --weight 55.85
# lattice parameter  0.2864 nm
# atoms per cell     2
# coordination       8
# density            7.874 g/cm^3
```

Handbook values are 8.96 and 7.87 g/cm³; the small gaps come from rounded radii.

## The comparison that matters

Copper (FCC, 12 slip systems) is ductile; iron at room temperature (BCC, 8
neighbours, fewer easy slip systems) is stronger and exhibits a ductile–brittle
transition. Density alone does not explain that — the slip geometry does. The
calculation proves the structure; the property argument needs the slip systems.
