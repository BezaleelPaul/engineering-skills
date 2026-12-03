# Example: a good cube and an open one

```sh
python3 tools/stl_check.py analyse cube.stl
# format        binary
# triangles     12  vertices 8
# bbox          [0, 0, 0] .. [1, 1, 1]
# volume        1
# degenerate    0
# boundary      0 bad edge(s)
# WATERTIGHT
```

Remove one face (two triangles) and the same command reports boundary edges:

```sh
python3 tools/stl_check.py analyse open.stl
# triangles     10  vertices 8
# boundary      8 bad edge(s)
# NOT WATERTIGHT
# exit 1
```

A slicer would have discovered this after accepting the file; the check finds it
before printing.

## Unit check

A 25.4 mm cube exported in inches shows `bbox [0,0,0] .. [1,1,1]` with volume 1.
That is the tell: the dimensions are 1 unit, not 25.4. Re-export in millimetres
or scale deliberately.
