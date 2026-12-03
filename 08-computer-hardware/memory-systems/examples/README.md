# Example: the second level pays

```sh
python3 tools/memory.py amat --hit 4 --miss-rate 0.05 --miss-penalty 100
# AMAT 9.00 cycles
```

```sh
python3 tools/memory.py hierarchy --l1-hit 4 --l1-miss 0.05 \
  --l2-hit 12 --l2-miss 0.2 --memory 200
# AMAT 6.60 cycles  global miss 0.0100
```

The L2 hit costs 12 cycles, more than an L1 hit, and still lowers AMAT from 9.0 to
6.6: it filters 80% of the L1 misses before they reach the 200-cycle memory. The
global miss rate falls from 5% to 1%.

## When a bigger L1 does nothing

If the working set already fits, the miss rate is compulsory and capacity adds no
hits — only latency and area. The counters show the miss class; the model shows
what each class is worth. Without the counters, cache sizing is guesswork with a
spreadsheet.

## Latency and bandwidth

A streaming kernel can hit peak bandwidth with a 0% hit rate, because every access
is a compulsory miss it wanted anyway. AMAT is the wrong lens there; bytes per
second is. That is why the two numbers are computed separately.
