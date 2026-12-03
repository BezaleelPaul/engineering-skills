# Example: the effect sets the process

```sh
python3 tools/avionics.py dal --effect catastrophic
# DAL A  (catastrophic)
```

A catastrophic effect drives DAL A and the most rigorous software process. The
same team writing the same C for a minor function has DAL D and a different evidence
burden. The code may look identical; the assurance does not.

```sh
python3 tools/avionics.py bus --bits-per-frame 64 --frames-per-second 100 \
  --bandwidth 100000
# utilisation 6.4%
```

Comfortable at 100 frames/s. At 1,000 frames/s the load is 64%, and a burst of
queued messages can exceed the link. The worst-case rate is the design point; the
average is a comfort.

## Partitioning

Two functions on one module need time and space partitioning, or the DAL A function
inherits the DAL C function's failure modes. A shared buffer is a shared fate.
