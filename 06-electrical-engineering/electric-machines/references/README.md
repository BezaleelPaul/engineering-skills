# References

- Fitzgerald, Kingsley & Umans, *Electric Machinery* — machine theory.
- Hughes & Drury, *Electric Motors and Drives* — selection and control.
- `ee.power-electronics` — the inverter/drive.
- `ee.magnetics` — flux, torque and loss origin.

## Tool limits

`motor.py` is a steady-state power-balance calculator. It does not model
acceleration/inertia, field weakening, iron loss versus flux, or thermal
transients; those need the motor's curves and a dynamic model.
