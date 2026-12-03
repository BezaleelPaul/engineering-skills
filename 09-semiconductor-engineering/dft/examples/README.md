# Example: test time is arithmetic

```sh
python3 tools/dft.py scan --flops 10000 --chains 100 \
  --shift-freq 50000000 --patterns 1000
# test time 2.02 ms  (101 cycles/pattern)
```

10,000 flops in 100 chains is 100 shift cycles plus one capture. At 50 MHz, 1,000
patterns take about 2 ms. Doubling the chains halves the shift time; doubling the
patterns doubles the total. Neither is free — chains cost routing and pins,
patterns cost ATPG time.

```sh
python3 tools/dft.py coverage --detected 9800 --total 10000
# coverage 98.00%  undetected 200
```

200 undetected stuck-at faults. The plan is not "raise the percentage"; it is to
look at which 200 and whether they correspond to the defects the line actually
sees. A coverage number without that correlation is a report, not a control.
