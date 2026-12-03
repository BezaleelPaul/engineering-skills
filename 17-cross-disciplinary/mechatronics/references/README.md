# References

- Bolton, *Mechatronics* — system integration.
- Horowitz & Hill, *The Art of Electronics* — grounding and noise.
- White, *Making Embedded Systems* — real-time and safety.
- `rob.dynamics-control` — tuning the loop inside the budget.

## Tool limits

`budget.py` sums planned latencies. It does not measure jitter, worst-case
execution or interrupt latency; those require instrumentation on the target.
