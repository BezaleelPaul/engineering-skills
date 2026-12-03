# Example: a filter, a failing margin, a distance

```sh
python3 tools/emc.py filter --l 10e-6 --c 1e-6 --f 1e6
# fc 50329.2 Hz
# attenuation 51.9 dB at 1000000.0 Hz
```

The corner is at 50 kHz; the offender at 1 MHz is two decades above it, so a
second-order filter gives about 40 × 2 = 80 dB asymptotically — the tool reports
51.9 dB using `40 log10(f/fc)` from the corner, which is the magnitude at that
point, not the asymptotic slope extrapolation.

## A failing result

```sh
python3 tools/emc.py margin --limit 40 --measured 45
# margin -5.0 dB  FAIL
```

Five decibels over the limit. A filter with 11 dB at that frequency would give
6 dB of design margin, not 1 dB.

## Distance

```sh
python3 tools/emc.py distance --value 45 --from 3 --to 10
# 45.0 dB at 3 m -> 34.5 dB at 10 m
```

The same emission is 10.5 dB lower at 10 m. If the limit is specified at 10 m, 34.5
is the number to compare — and 45 at 3 m is not a failure by itself.

## Where the 5 dB comes from

Usually the return path. A switching node with a long ground return turns the
input cable into a dipole. The filter helps the differential noise and does nothing
for the common-mode current; a common-mode choke or a re-layout is the fix.
