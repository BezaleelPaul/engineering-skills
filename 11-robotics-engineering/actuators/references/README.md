# References

- Hughes & Drury, *Electric Motors and Drives* — torque-speed, thermal limits.
- Siciliano et al., *Robotics* — transmissions and joint actuation.
- `ee.electric-machines` — the motor model and losses.
- `mech.machine-design` — gearbox bearings, shafts and fits.
- `rob.dynamics-control` — tuning the loop around the selected actuator.

## Tool limits

`drive.py` does arithmetic on quasi-static segments. It does not model inductance,
current limits, field weakening or the thermal time constant, so a motor that
passes the RMS check can still overheat in a short, repeated burst. Measure the
temperature at the real duty.
