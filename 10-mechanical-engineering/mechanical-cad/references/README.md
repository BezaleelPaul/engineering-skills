# References

- ASME Y14.5 — the authoritative GD&T standard.
- ISO 286 / ANSI B4.2 — limit and fit tables.
- FreeCAD documentation — parametric modelling and TechDraw.
- Shigley, *Mechanical Engineering Design* — fits, tolerances and design practice.

## Tool limits

`stack.py` handles independent, symmetric tolerances. It does not model GD&T
bonus tolerance, correlated dimensions, or non-normal distributions; those need a
Monte Carlo analysis with a real process model.
