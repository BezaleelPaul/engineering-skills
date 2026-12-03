# References

- Weste & Harris, *CMOS VLSI Design* — layout and timing.
- Kahng et al., *VLSI Physical Design* — algorithms and flow.
- `semi.rtl-design` — the netlist.
- `semi.cmos-process` — design rules.
- `semi.yield-reliability` — what defects do to the layout.

## Tool limits

`physical.py` estimates core area and Elmore wire delay. It does not place, route,
extract or time a design. It supplies the first-order numbers that decide whether a
floorplan and a frequency target are plausible at all.
