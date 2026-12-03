# References

- Chu, *FPGA Prototyping by Verilog Examples* — RTL practice.
- Kilts, *Advanced FPGA Design* — timing, pipelining, resources.
- Vendor timing-closure and CDC guides — the constraints that make analysis valid.
- `el.digital-logic` — combinational and sequential foundations.
- `rtl-design-review` — reviewing RTL before synthesis.

## Tool limits

`timing.py` is a hand budget: one launch, one capture, one combinational delay. It
does not know cell delays, routing, clock trees or multi-cycle paths. Use it to
decide whether a target is plausible and where to pipeline; use static timing
analysis with real constraints to sign off.
