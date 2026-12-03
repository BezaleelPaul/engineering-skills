# References

- May & Spanos, *Semiconductor Manufacturing and Process Control* — yield.
- Jensen, *Burn-in* — screening.
- `res.statistics` — distributions and intervals.
- `semi.cmos-process` — where defects originate.
- `semi.packaging` — a wear-out mechanism.

## Tool limits

`yield.py` computes three defect-limited yield models and an Arrhenius acceleration
factor. It does not model critical area, redundancy repair, voltage or humidity
acceleration, or failure distributions. It bounds yield and life; inspection and
qualification supply the evidence.
