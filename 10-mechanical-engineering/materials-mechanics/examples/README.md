# Example: shaft under axial, bending and torsion

```sh
python3 tools/combined.py analyse --axial 10e6 --bending 50e6 \
    --torsion 40e6 --yield 250e6
```

```
sigma_x            60.000 MPa
tau_xy             40.000 MPa
principal 1        80.000 MPa
principal 2        -20.000 MPa
max shear          50.000 MPa
von Mises          91.652 MPa
safety factor      2.728
safe against yield
```

Interpretation:

- `σx = 10 + 50 = 60 MPa`; principals are 80 and −20 MPa.
- von Mises 91.65 MPa is the equivalent uniaxial stress to compare with yield.
- 2.73 is the static margin. If the shaft rotates, fatigue governs, and
  `mat.mechanical-behavior` must be applied next.

## Brittle alternative

For a cast-iron version, the maximum principal stress (80 MPa) is compared with
the tensile strength, not yield, and von Mises would be the wrong criterion.
