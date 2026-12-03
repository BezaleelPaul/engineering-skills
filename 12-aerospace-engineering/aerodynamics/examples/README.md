# Example: lift at sea level and at altitude

```sh
python3 tools/aero.py lift --rho 1.225 --v 50 --s 16 --cl 1.2
# lift 29400.0 N  q 1531.3 Pa
```

A 16 m² wing at 50 m/s and CL 1.2 lifts 29.4 kN. Dynamic pressure is 1.53 kPa.

```sh
python3 tools/aero.py isa --altitude 10000
# T 223.3 K  p 26436 Pa  rho 0.4127 kg/m3
```

At 10 km the density is a third of sea level. The same wing and CL need about 86 m/s
for the same lift — a 72% higher true airspeed, which is why high-altitude designs
carry more wing area or a higher cruise CL.

## Induced drag

```sh
python3 tools/aero.py drag --cd0 0.02 --cl 0.6 --ar 8 --e 0.8
# CD ...  L/D ...
```

At high CL, induced drag dominates; at low CL, parasite drag does. The L/D peak is
where the two curves cross, and it moves with aspect ratio.
