# Example: stalls eat the pipeline

```sh
python3 tools/cpu.py pipeline --depth 5 --stall-rate 0.2 --stall-cycles 2
# speedup 3.571x  CPI 1.400
```

A five-stage pipeline could be five times faster. With 20% of instructions stalling
two cycles, it is 3.57 times faster. The difference is the hazard cost, and it is
where the design effort goes.

```sh
python3 tools/cpu.py branch --miss-rate 0.05 --penalty 15
# branch CPI penalty 0.750  effective CPI 1.750
```

5% misses at 15 cycles add 0.75 to CPI. Cut the miss rate to 1% and the penalty
falls to 0.15 — a 0.6 CPI improvement, worth more than a clock bump in
branch-heavy code.

## Depth versus penalty

A deeper pipeline raises both the ideal speedup and the misprediction penalty. At
some depth the second wins for a branchy workload; that is why server cores and
embedded cores choose different depths.
