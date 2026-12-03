# Fundamentals

## Unit cells

| Structure | Atoms/cell | Coordination | APF |
|---|---:|---:|---:|
| SC | 1 | 6 | 0.5236 |
| BCC | 2 | 8 | 0.6802 |
| FCC | 4 | 12 | 0.7405 |
| HCP | 6 | 12 | 0.7405 |

APF is the fraction of the cell occupied by hard spheres. FCC and HCP are close
packed; SC is not a real metal structure but the simplest teaching case.

## Lattice parameter from radius

| Structure | Relation |
|---|---|
| SC | `a = 2r` |
| BCC | `a = 4r/√3` |
| FCC | `a = 4r/√2` |
| HCP | `a = 2r`, `c = 1.633a` (ideal) |

## Density

```
ρ = n·A / (N_A · a³)
```

with `n` atoms per cell, `A` atomic weight and `a` the lattice parameter in cm.
This is the quickest way to check that a structure assignment is right.

## Miller indices

`(hkl)` names a plane, `[hkl]` a direction. In cubic systems,
`d_hkl = a/√(h²+k²+l²)` — the link to diffraction.

## Structure → properties

FCC metals (Cu, Al, Au) are ductile because they have 12 slip systems. HCP metals
(Mg, Zn) have fewer active systems and are more brittle at room temperature. BCC
(Fe) is strong and shows a ductile–brittle transition.
