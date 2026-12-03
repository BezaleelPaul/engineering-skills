# Example: the mass ratio

```sh
python3 tools/space.py rocket --isp 300 --m0 1000 --mf 100
# delta-v 6775 m/s  (mass ratio 10.0)
```

A mass ratio of 10 at 300 s gives 6,775 m/s. Low Earth orbit needs about 9,400 m/s
including losses, so one stage at this ratio falls short by 2.6 km/s — hence
staging.

```sh
python3 tools/space.py orbit --altitude 400
# 7.673 km/s  period 92.4 min
```

The orbital velocity is the floor; the launch budget adds gravity and drag losses on
top.

```sh
python3 tools/space.py hohmann --r1 6771 --r2 42164
# dv1 2.42?  dv2 1.47?  total ...
```

A geostationary transfer costs roughly 3.9 km/s from low orbit, mostly in the first
burn. Plane changes are separate and often larger than the altitude change.

## Where budgets fail

A budget that lists only orbital velocity is 1.5–2 km/s optimistic. That is not a
rounding error; it is the difference between a payload and no payload.
