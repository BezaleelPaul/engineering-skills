# References

- Lau, *Semiconductor Packaging*.
- Tummala, *Fundamentals of Microsystems Packaging*.
- `hw.thermal-mechanical` — the thermal path.
- `semi.cmos-process` — the die.
- `mat.mechanical-behavior` — fatigue mechanics.

## Tool limits

`package.py` computes an average shear strain and a Coffin-Manson cycle estimate
from a length, mismatch, swing and joint height. It does not model creep,
intermetallics, voids, underfill or the full geometry. It shows the scaling and the
dominant terms; temperature cycling is the evidence.
