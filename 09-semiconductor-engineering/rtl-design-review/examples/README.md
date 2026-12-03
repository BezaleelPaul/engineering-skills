# Example: blocking assignment in a clocked block

```verilog
always @(posedge clk) begin
  q = a;          // wrong: blocking in sequential logic
end
```

```sh
python3 tools/rtl_lint.py bad_blocking.sv
# bad_blocking.sv:2: error: blocking assignment in a clocked block; use '<='
```

Fix and re-run:

```verilog
always_ff @(posedge clk) q <= a;
```

## Example: latch from a missing case default

```verilog
always_comb
  case (sel)
    2'b00: y = 1'b0;
    2'b01: y = 1'b1;
  endcase
```

```sh
python3 tools/rtl_lint.py bad_latch.sv
# bad_latch.sv:2: error: case without default infers a latch
```

Add `default: y = 1'b0;` and the finding disappears. Confirm with synthesis that
the latch is gone; the linter is a pre-check, not proof.
