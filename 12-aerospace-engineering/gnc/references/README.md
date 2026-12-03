# References

- Zarchan, *Tactical and Strategic Missile Guidance*.
- `rob.sensors-estimation` — the navigation filter.
- `rob.dynamics-control` — the control loop.
- `aero.flight-dynamics` — the vehicle.
- `aero.avionics` — the implementation.

## Tool limits

`gnc.py` computes proportional-navigation acceleration and a lead angle. It does not
model the filter, the control loop, vehicle dynamics or saturation. It gives the
guidance arithmetic; the 6-DOF simulation and flight test decide.
