# References

- Seborg et al., *Process Dynamics and Control*.
- Åström & Hägglund, *PID Controllers*.
- `rob.dynamics-control` — control fundamentals.
- `xd.mechatronics` — loop timing and sampling.
- `chem.process-safety` — why control is not a safety function.

## Tool limits

`control.py` computes Ziegler-Nichols and IMC gains from a first-order-plus-dead-time
model. It does not simulate the loop, model valve nonlinearity or noise, or check
robustness margins. It gives a starting point; the step and disturbance responses on
the plant decide.
