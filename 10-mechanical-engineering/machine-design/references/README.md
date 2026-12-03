# References

- Shigley, *Mechanical Engineering Design* — bearings, shafts, fasteners, fits.
- Norton, *Machine Design* — integrated selection.
- ISO 281 — rating life; ISO 76 — static ratings.
- `mech.materials-mechanics` — fatigue and stress behind the life check.

## Tool limits

`bearing.py` computes basic rating life from a single `C`, `P`, speed and
exponent. It does not compute `P` from radial/axial components, does not apply the
ISO 281 life modification factor for lubrication and contamination, and does not
handle a load spectrum. Those are the inputs that decide real life; the tool makes
the arithmetic and its sensitivity visible.
