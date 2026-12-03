# Example: 10 ns period, two paths

```sh
python3 tools/timing.py analyze --period 10 --tco 1 --tcomb 4 --tsu 1 \
  --thold 0.5 --tcomb-min 2
# setup slack +4.000  MET
# hold slack  +2.500  MET
# fmax        0.167 GHz
```

The same logic at 100 MHz (10 ns) meets with margin. At 200 MHz (5 ns):

```sh
python3 tools/timing.py analyze --period 5 --tco 1 --tcomb 4 --tsu 1
# setup slack -1.000  VIOLATED
```

## The fix

Split the 4 ns combinational block with a register. The path becomes 2 ns of logic
plus a register, and the new limit is well above the target. The cost is one clock
of latency — a real architectural trade, not a compiler flag.

## Skew is not free

A half-nanosecond positive skew adds 0.5 ns to setup slack and removes 0.5 ns from
hold slack. Designs that "fix setup with skew" often discover the hold violation
later, at a different temperature.

## Hold ignores frequency

Hold is checked on the shortest path at the capture edge. Running the clock slower
does not help, because the data can still arrive too early. That asymmetry is why
hold violations are fixed with delay or skew, never with period.
