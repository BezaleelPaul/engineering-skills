# Example: forward and inverse

```sh
python3 tools/arm.py fk --l1 1 --l2 1 --t1 30 --t2 60
# x = 1.366025  y = 1.366025
```

```sh
python3 tools/arm.py ik --l1 1 --l2 1 --x 1.2 --y 0.5
# reach 1.3000 of 2.0000
#   solution 1: ...
#   solution 2: ...
```

Two poses reach the same point. The controller chooses by joint limits and
clearance.

## Unreachable

```sh
python3 tools/arm.py ik --l1 1 --l2 1 --x 2.5 --y 0
# error: point (2.5, 0) is outside the workspace
```

Commanding this would either fault or silently clamp. Rejecting it in software is
the correct behaviour.
