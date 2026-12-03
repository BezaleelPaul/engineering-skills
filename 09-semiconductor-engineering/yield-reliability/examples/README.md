# Example: area and the model spread

```sh
python3 tools/yield.py wafer --defect-density 0.5 --area 1.0
# yield Poisson 0.607  Murphy 0.619  Seeds 0.667
```

A 1 cm² die at half a defect per cm² yields 61–67% depending on the model. The
spread is not noise; it is the difference between assuming random and clustered
defects.

Double the die area to 2 cm² and Poisson alone falls to `e^{-1} = 36.8%`. That is
why large dies carry a yield penalty that the transistor budget rarely accounts
for.

```sh
python3 tools/yield.py arrhenius --ea 0.7 --t-use 55 --t-stress 125
# acceleration factor 77.6x
```

A 1,000-hour test at 125 °C models about 78,000 hours at 55 °C — provided the
failure mechanism has that activation energy. Applied to the wrong mechanism, the
same arithmetic produces a number that is precise and false.
