# Procedure: validate exchanged geometry

1. Choose the format: STEP for solids, STL/3MF for printing.
2. Export with an explicit unit setting.
3. Run `tools/stl_check.py analyse` for mesh files.
4. Confirm watertight and zero degenerate triangles.
5. Confirm bbox against a known dimension.
6. Confirm volume is plausible.
7. For CAE, mesh and check element quality separately.
8. Record export settings and the check result with the file.

**Acceptance:** watertight, units confirmed, volume plausible, quality checked
for CAE.

**Stop:** dirty mesh that the source cannot repair.

**Rollback:** keep source CAD; exchange files are generated artifacts.
