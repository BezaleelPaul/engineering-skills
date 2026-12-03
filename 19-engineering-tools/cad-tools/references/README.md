# References

- STL specification — binary header, facet records, ASCII grammar.
- FreeCAD documentation — export, mesh workbench, repair.
- CalculiX/PrePoMax — element quality and solver expectations.
- `mechanical-cad` — the drawing and tolerance side of the same part.

## Tool limits

`stl_check.py` validates triangle meshes for watertightness, degeneracy, bbox and
volume. It does not detect self-intersections, check STEP validity, or assess
element quality after CAE meshing.
