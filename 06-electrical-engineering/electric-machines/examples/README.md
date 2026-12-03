# Example: 48 V motor and a gearbox

```sh
python3 tools/motor.py dc --voltage 48 --current 10 --speed 3000 --torque 1.4
# input     480.00 W
# output    439.82 W
# losses    40.18 W
# efficiency 91.63%
```

A plausible operating point: 440 W mechanical from 480 W electrical.

## Sizing through a 10:1 gearbox

```sh
python3 tools/motor.py sizing --load-torque 2 --load-speed 300 --gear 10 --efficiency 0.8
# motor speed   3000.0 rpm
# motor torque  0.2500 N m
# motor power   78.54 W
```

The load needs 2 N·m at 300 rpm. Through a 10:1 gearbox at 80% efficiency the
motor sees 0.25 N·m at 3000 rpm. Ignoring gearbox efficiency would understate the
motor torque by 20% and the thermal load with it.

## The low-speed trap

Run at 300 rpm without the gearbox and the same torque needs the same current with
far less cooling. The motor may survive minutes and fail in an hour; the
calculator gives the operating point, the thermal check gives the verdict.
