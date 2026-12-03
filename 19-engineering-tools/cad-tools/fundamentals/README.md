# Fundamentals

## Formats

| Format | Holds | Use |
|---|---|---|
| STEP | B-rep solid, exact surfaces | CAD exchange, CAE source |
| IGES | older B-rep/surface | legacy exchange |
| STL | triangle mesh, no units in the file | printing, surface CAE |
| 3MF | mesh + units + materials | modern printing |

STL has no unit field: the receiving tool guesses. Always verify a dimension.

## Watertightness

For a closed solid, every edge is shared by exactly two triangles and every
triangle is consistently wound. Open edges mean the slicing/simulation result is
undefined.

## Normals and winding

Volume is computed from oriented triangles. Inconsistent winding makes volume
wrong and renders inside-out; recalculate normals in the source or mesh tool.

## Tessellation

Curved surfaces are approximated by triangles. A tighter chord tolerance means
more triangles and slower CAE; a loose one makes a faceted part. Choose by the
smallest feature, not by file size.

## CAE mesh quality

Validity is not quality: aspect ratio, skewness and Jacobian matter for solver
stability. Repairing watertightness does not fix a sliver element.
