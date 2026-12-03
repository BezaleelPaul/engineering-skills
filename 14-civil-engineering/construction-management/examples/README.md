# Example: behind and over

```sh
python3 tools/evm.py evm --bac 1000000 --pv 400000 --ev 350000 --ac 380000
# CPI 0.921  SPI 0.875  EAC 1085714  VAC -85714
```

At the data date, 400k of work was planned, 350k was earned, and 380k was spent.
The cost performance is 0.921 and the schedule performance 0.875: over budget and
behind.

The forecast at the current efficiency is 1.086M — an 86k overrun. That is the
number to report, with its assumption: "if the current productivity continues".

## What changes the forecast

A credible recovery plan changes the critical path and the productivity, and the
forecast is re-run. A statement that "we will recover" without either is a hope with
a spreadsheet.
