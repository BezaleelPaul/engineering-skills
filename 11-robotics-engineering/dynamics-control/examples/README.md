# Example: P offset, then PI

```sh
python3 tools/pid.py sim --k 2 --tau 0.5 --kp 4 --ki 0 --kd 0
# final 0.888889, steady-state error 0.111111
# overshoot 0.00%, settle time ...
```

```sh
python3 tools/pid.py sim --k 2 --tau 0.5 --kp 4 --ki 2 --kd 0
# final ~1.0, steady-state error ~0
```

```sh
python3 tools/pid.py sim --k 2 --tau 0.5 --kp 20 --ki 5 --kd 0 --limit 5
# peak input <= 5 (actuator limit)
```

## Reading it

P alone leaves `1/(1+KKp)` offset — here 11%. Integral removes it. More gain
speeds the response and costs overshoot and actuator demand. The limit is not a
detail: a controller that assumes unlimited torque is a simulation, not a design.
