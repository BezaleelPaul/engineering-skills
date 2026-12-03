---
name: cad-tools
description: Move geometry between CAD, printing and simulation without corrupting it - STL/STEP exchange, watertightness, normals, units, bounding box and volume checks, plus mesh-quality basics. Use when a slicer or solver rejects a model, when a file's scale looks wrong, or before trusting a mesh in a CAE run.
origin: Engineering-Intelligence/engineering-skills
---

# 1. Definition and objectives

Geometry is only useful if the next tool can read it. This skill verifies the
mesh before printing or simulating, and catches the failures that look like
software bugs.

Taxonomy subdomain: `tool.cad-cae` (prerequisite `mech.cad`).

# 2. Prerequisite knowledge

- Solid vs surface modelling
- STL (triangles) vs STEP (B-rep)
- Mesh quality: aspect ratio, skewness, watertightness
- Units and coordinate frames

# 3. Level classification

| Level | Capability |
|---|---|
| 1 Basic | Export and open a model in another tool |
| 2 Intermediate | Validate watertightness, normals, units and volume before use |
| 3 Advanced | Design CAD→CAE pipelines, mesh sensitivity and defeaturing |
| 4 Expert | Tooling or methods adopted across a design team |

This skill is written at **level 2**.

# 4. Tools and dependencies

```
tools/stl_check.py    format, triangles, bbox, volume, degenerate, watertight
tests/test_stl_check.py
```

Checks triangle meshes only. STEP/B-rep validity needs the CAD kernel; volume and
watertightness checks still apply after conversion.

# 5. Engineering methodology

1. **Prefer STEP for solids**, STL for printing or surface exchange.
2. **Check watertightness before printing**: every edge shared by exactly two
   triangles.
3. **Check the bounding box against the intended size** — most "wrong scale"
   reports are unit errors (mm vs inch).
4. **Check volume**, not just appearance; a flipped normal can make an inside-out
   solid.
5. **Never simulate on a dirty mesh**: degenerate triangles poison solvers.

# 6. Practical implementation procedures

1. Export and validate:

   ```sh
   python3 tools/stl_check.py analyse cube.stl
   # format binary
   # triangles 12  vertices 8
   # bbox [0, 0, 0] .. [1, 1, 1]
   # volume 1
   # boundary 0 bad edge(s)
   # WATERTIGHT
   ```

2. If not watertight, repair the source model, not the STL.
3. Confirm units by measuring a known dimension.
4. For CAE, check element quality after meshing (aspect ratio, skewness).
5. Record the export settings and the validation result with the file.

**Acceptance:** watertight, zero degenerate triangles, bbox matches the design,
volume plausible.

**Stop condition:** the mesh is dirty and the source cannot be repaired — stop;
do not print or simulate it. **Rollback:** keep the source CAD; the exchange file
is disposable output.

# 7. Common mistakes and debugging

| Symptom | Cause | Fix |
|---|---|---|
| Slicer adds walls everywhere | non-manifold/open mesh | repair source, re-export |
| Model 25.4× too small | inch/mm unit mismatch | export in mm, check bbox |
| Solver inverts pressure | flipped normals | recalculate outward normals |
| Volume negative or tiny | inconsistent winding | fix orientation |
| Huge file, slow sim | over-tessellated curved surfaces | tolerance/chord height control |
| CAE diverges at one region | sliver/degenerate elements | defeature and remesh |

# 8. Real-world examples

A unit cube exported twice, once as ASCII and once as binary, validates
identically:

```
format        binary
triangles     12  vertices 8
bbox          [0, 0, 0] .. [1, 1, 1]
volume        1
degenerate    0
boundary      0 bad edge(s)
WATERTIGHT
```

Remove two triangles (one face) and the same check reports boundary edges and
`NOT WATERTIGHT`, which is exactly what a slicer would discover later.

# 9. Safety and reliability considerations

- A watertight mesh can still self-intersect; visual inspection remains necessary.
- For structural simulation, mesh convergence is separate from mesh validity
  (`tool.simulation`).
- Keep the source CAD under version control; exchange files are generated.
- Unit errors in medical or safety parts are dangerous; verify a known dimension.

# 10. Assessment and validation

- `python3 -m unittest discover -s tests` passes.
- Given a model, the learner reports watertightness, units and volume, and
  decides whether it can be printed or simulated.
- A reviewer can rerun the check on the same file.

# 11. Sources and attribution

- STL file format specification — binary/ASCII layout.
- FreeCAD documentation — export and mesh repair workflow.
- CalculiX/PrePoMax documentation — mesh quality for structural analysis.

# 12. Competency requirements for progression

- **L1:** export and open geometry.
- **L2:** validate mesh, units and volume before use.
- **L3:** CAD→CAE pipeline and mesh sensitivity.
- **L4:** tooling adopted across a team.
