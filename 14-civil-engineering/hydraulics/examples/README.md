# Example: capacity and the velocity limits

```sh
python3 tools/hydraulics.py manning --n 0.013 --area 2 --radius 0.5 --slope 0.001
# Q 3.065 m3/s  V 1.53 m/s
```

A lined channel 2 m² in section, hydraulic radius 0.5 m, slope 0.1%. The capacity is
3.07 m³/s at 1.53 m/s — above the self-cleansing minimum and below the erosion
limit for concrete.

```sh
python3 tools/hydraulics.py rational --c 0.6 --intensity 50 --area 2
# Q 0.1667 m3/s
```

A 2 ha car park with 60% runoff under 50 mm/h needs 0.17 m³/s. The channel above
carries it many times over; the design is set by the storm, not by the pipe.

## The two failures

Too slow and the drain silts; too fast and it scours. The window between is the
design, and both limits come from the material, not from the flow calculation
alone.
