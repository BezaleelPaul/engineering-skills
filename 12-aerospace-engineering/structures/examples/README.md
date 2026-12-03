# Example: the end condition is the design

```sh
python3 tools/structures.py buckling --e 70e9 --inertia 1e-6 --length 2 --k 0.5
# Pcr 6.909e+05 N  (Le 1.000 m)
```

A 2 m column, 70 GPa, `I = 1e-6 m⁴`, fixed-fixed: 691 kN. The same column
pinned-pinned:

```sh
python3 tools/structures.py buckling --e 70e9 --inertia 1e-6 --length 2 --k 1
# Pcr 1.728e+05 N
```

173 kN — a factor of four. A repair that changes a joint from fixed to pinned
removes three quarters of the buckling capacity, and the drawing may not show it.

## Bending is the easy check

```sh
python3 tools/structures.py beam --moment 1000 --c 0.05 --inertia 1e-6
# stress 5.000e+07 Pa
```

50 MPa against a 300 MPa allowable looks comfortable. The fatigue margin at a hole,
where the stress concentration is three, is 150 MPa nominal-equivalent — a different
answer to a different question.
