# Example: 24 V to 12 V at 2 A

```sh
python3 tools/converter.py buck --vin 24 --vout 12 --iout 2 --eff 0.9
# duty   0.5000
# pin    26.667 W  (pout 24.000 W)
# losses 2.667 W
# iin    1.111 A
```

```sh
python3 tools/converter.py loss --vin 24 --iout 2 --duty 0.5 \
    --f 100e3 --tr 20e-9 --tf 20e-9 --rds 0.05
# conduction  0.100 W
# switching   0.096 W
# total       0.196 W
```

Reading: the switch accounts for ~0.2 W of the 2.67 W loss budget. The remaining
~2.5 W is elsewhere — inductor DCR, gate drive, controller, capacitors. A design
review that focuses only on `Rds_on` is optimising 7% of the problem.

## At 10× the frequency

Switching loss rises to ~0.96 W, and the inductor can shrink. That is the real
trade: smaller magnetics versus higher switching loss and thermal load.
