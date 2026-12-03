# Example: resolution and die count

```sh
python3 tools/process.py resolution --wavelength 193 --na 0.93
# resolution 72.6 nm  DOF 111.6 nm
```

`k1 = 0.35` at 193 nm and NA 0.93 resolves about 73 nm. The depth of focus is only
112 nm — the process window, not the resolution, is what the integration team
fights for.

```sh
python3 tools/process.py dies --diameter 300 --die-x 10 --die-y 10 --edge 3
# gross dies 679
```

A 300 mm wafer with 10 mm dies and 3 mm edge exclusion holds about 679 gross sites.
At 90% yield, 611 good die; at 70%, 475. The difference between nodes is often that
yield curve, not the transistor.

## Why multi-patterning exists

A single 193 nm exposure cannot print much below ~40 nm pitch. Splitting the layer
across two masks doubles the mask count and the overlay budget, and that trade is
the economics of the node.
