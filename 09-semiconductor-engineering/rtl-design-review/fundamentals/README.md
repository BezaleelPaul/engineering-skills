# Fundamentals

## Two kinds of always

```verilog
always_ff @(posedge clk) q <= d;        // sequential: nonblocking
always_comb              y  = a & b;    // combinational: blocking
```

Using the wrong assignment in the wrong block is the most common RTL defect. It
can simulate correctly for years and then differ at synthesis.

## Latches

A combinational block that does not assign an output on every path infers a
level-sensitive latch. Latches are not inherently wrong, but unintended ones
break timing analysis and are usually a bug:

```verilog
always_comb
  case (sel)
    2'b00: y = a;
    2'b01: y = b;
    // missing default -> latch
  endcase
```

## Clock domains

Signals crossing from one clock domain to another need a synchroniser (2FF for
single-bit, async FIFO/handshake for buses). A direct wire is metastable, not
"usually fine".

## Reset

- Async assert, sync deassert is the usual safe pattern.
- Every register needs a defined reset value, or a documented reason (datapath
  registers that are always written before read).
- Mixing reset styles in one block is a review defect.

## Synthesis is the referee

Simulation proves intent; synthesis proves what the tool will build. Always
inspect the inferred latch/register report and the timing summary.
