# Fundamentals

## Datums

A datum is a reference surface or axis that locates the part in the assembly.
Choose datums from the faces that actually locate: a mounting face, a bore, a
slot. Inspection then matches function.

Primary (A) constrains three degrees of freedom, secondary (B) two, tertiary (C)
one.

## GD&T basics

| Symbol | Controls |
|---|---|
| flatness, straightness | form |
| position | location of a feature |
| perpendicularity, parallelism | orientation |
| concentricity, runout | rotation |
| profile | combined form and location |

Modifiers: `Ⓜ` at MMC allows bonus tolerance as the feature departs from maximum
material; use it only when function permits.

## Tolerance stack

```
nominal = Σ nominals
worst case = Σ |tolerances|
RSS = sqrt(Σ tolerance²)
```

Worst case is the guarantee; RSS assumes independent, centred distributions and
is appropriate only at volume.

## Fits

| Function | Fit |
|---|---|
| slides freely | clearance |
| locates, hand assembly | transition |
| transmits torque | interference |

Specify from a standard table (ISO 286 / ANSI B4.2), not from guessed numbers.

## Drawing completeness

Views, scale, units, material, finish, datums, tolerances, revision, title block.
A shop should not have to ask a question.
