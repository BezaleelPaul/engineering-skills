# Example: the three terms

```sh
python3 tools/arch.py time --instructions 1e9 --cpi 1.5 --clock-ghz 3
# time 0.500000 s  (2000.0 MIPS)
```

One billion instructions at 1.5 cycles each, on a 3 GHz clock. Halve any term by
two and the time halves; the arithmetic is the model.

```sh
python3 tools/arch.py cpi --base 1 --stalls 0.2 --stall-cycles 10
# effective CPI 3.000
```

A 20% stall rate costing 10 cycles triples the CPI. That is what a cache miss does
to a core with a fast clock and a slow memory system — and it is why CPU and memory
speed cannot be chosen independently.

## The clock trap

Doubling the clock from 3 to 6 GHz halves the cycle time, but if the memory latency
stays at 100 ns, it becomes twice as many cycles in relative terms. A memory-bound
workload gains nothing and may lose to power and thermal limits. The equation shows
where to look; only the measurement shows whether the assumption held.
