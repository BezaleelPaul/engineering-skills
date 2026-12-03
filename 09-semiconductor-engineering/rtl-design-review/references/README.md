# References

- Sutherland & Mills, *RTL Modeling with SystemVerilog* — the assignment rules and
  synthesis semantics that drive this checklist.
- lowRISC Verilog Coding Style Guide — concrete conventions used by a real
  silicon project.
- `verilator --lint-only`, `iverilog`, OpenROAD — the actual gates; the bundled
  tickler is a fast pre-check.
- Taxonomy: `semi.rtl-design` and `el.hardware-verification`.

## Note on the bundled linter

It is regex-based and intentionally conservative. It catches blocking/nonblocking
mixes, missing case defaults and combinational `if` without `else` in common
formattings. It will miss structurally nested cases and macros; that is why the
real linter and synthesis report are part of the procedure.
