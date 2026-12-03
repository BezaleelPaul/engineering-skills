# References

- Craig, *Introduction to Robotics* — FK/IK and frames.
- Lynch & Park, *Modern Robotics* — workspace and singularities.
- `rob.dynamics-control` — what to do with the pose.

## Tool limits

`arm.py` handles a planar two-link arm with ideal joints. Real arms need 3D
transforms, offsets and calibration; the reasoning transfers, the equations do not.
