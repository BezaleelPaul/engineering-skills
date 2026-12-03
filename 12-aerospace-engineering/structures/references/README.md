# References

- Megson, *Aircraft Structures*.
- Bruhn, *Analysis and Design of Flight Vehicle Structures*.
- `mech.materials-mechanics` — stress and fatigue.
- `aero.aerodynamics` — the loads.
- `mech.fea` — detailed stress analysis.

## Tool limits

`structures.py` computes bending stress and Euler buckling for a prismatic member.
It does not model thin-walled sections, combined loading, post-buckling, composites
or aeroelasticity. It gives the first-order margin; the detailed analysis and the
test decide.
