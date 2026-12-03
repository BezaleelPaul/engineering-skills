# Example: a geared joint

```sh
python3 tools/drive.py torque --force 200 --radius 0.05 --gear 10 --efficiency 0.9
# joint torque 10.000 N·m
# motor torque 1.111 N·m
```

```sh
python3 tools/drive.py reflect --inertia 0.02 --gear 10
# reflected inertia 0.000200 kg·m²
```

```sh
python3 tools/drive.py rms --torque 4,2,1 --time 1,3,2
# RMS torque 2.236 N·m  peak 4.000 N·m  cycle 6.00 s
```

## Reading the duty

A motor rated 3 N·m continuous and 6 N·m peak fits: RMS 2.24 < 3, peak 4 < 6. A
motor rated 2 N·m continuous does not, even though it survives every individual
segment. That gap between "works" and "survives" is the RMS calculation.

## Ratio trade

| Ratio | Motor torque | Reflected inertia | Back-drivable |
|---|---|---|---|
| 1 | 11.1 N·m | 0.0200 | yes |
| 10 | 1.11 N·m | 0.0002 | marginal |
| 100 | 0.11 N·m | 0.000002 | no |

The higher ratio makes the motor's job easy and the joint stiff. It also makes the
joint unable to be moved by hand, which may be a safety requirement or a safety
hazard depending on the robot.
