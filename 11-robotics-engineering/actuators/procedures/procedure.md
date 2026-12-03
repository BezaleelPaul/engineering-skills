# Procedure: size an actuator

1. Write the duty cycle with torque and duration per segment.
2. Compute joint torque from force and radius.
3. Reflect to the motor through ratio and efficiency.
4. Reflect load inertia by `1/N²`; add rotor inertia.
5. Compute RMS and peak torque.
6. Check motor continuous/peak torque and speed at the required ratio.
7. Check gearbox peak rating, backlash and efficiency.
8. Decide the failure mode: brake, back-drivable, or self-locking.
9. Test thermal rise at the real duty.

**Acceptance:** RMS/peak within ratings, speed within limits, thermal rise
measured, failure mode defined.

**Stop:** RMS exceeds the continuous rating.

**Rollback:** keep the previous actuator until tested.
