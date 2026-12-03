# References

- Anderson, *Introduction to Flight* — performance.
- Etkin & Reid, *Dynamics of Flight* — stability and control.
- `aero.aerodynamics` — lift and drag.
- `rob.dynamics-control` — control.
- `aero.gnc` — guidance and autopilot.

## Tool limits

`flight.py` computes point-mass climb and level-turn performance. It does not model
stability derivatives, transients, control response or the full envelope. It gives
the performance arithmetic; a 6-DOF simulation and flight test give the dynamics.
