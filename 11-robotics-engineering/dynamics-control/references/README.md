# References

- Ogata, *Modern Control Engineering* — PID and stability.
- Åström & Murray, *Feedback Systems* — practical design.
- Siciliano et al., *Robotics* — robot-specific control.
- `xd.mechatronics` — the loop budget around the controller.

## Tool limits

`pid.py` simulates a first-order plant with ideal sensing and no delay. Real
loops have transport delay, noise and changing plant gain; measure those before
trusting the gains.
