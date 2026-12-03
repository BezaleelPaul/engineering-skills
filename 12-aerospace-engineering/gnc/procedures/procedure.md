# Procedure: design a GNC loop

1. Define the state, the sensors and the accuracy requirement.
2. Design the navigation filter; check the innovation.
3. Choose the guidance law and compute the command.
4. Check the command against the vehicle limits.
5. Design the control loop with margin to the estimate's bandwidth.
6. Simulate with sensor noise, lag and saturation.
7. Add fault detection and a reversion mode.
8. Flight-test within a geofence.

**Acceptance:** command computed and within limits, loop stable with noise, faults
detected.

**Stop:** the required command exceeds the vehicle.

**Rollback:** keep the previous law until simulated and tested.
