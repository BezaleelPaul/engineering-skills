---
name: fpga-development
description: Take RTL to a working FPGA - setup and hold slack, maximum frequency from the data path, clock-domain crossing, resource budgeting and testbenches, with a runnable timing calculator. Use when a design meets at 50 MHz and fails at 100, when two clocks meet, or when simulation passes and hardware does not.
origin: Engineering-Intelligence/engineering-skills
---

# 1. Definition and objectives

FPGA work is concurrent hardware described by sequential-looking code. The two
facts that decide whether it runs are timing and clock-domain crossing. This skill
makes the timing arithmetic explicit before synthesis.

Taxonomy subdomain: `el.fpga-development` (prerequisite `el.digital-logic`).

# 2. Prerequisite knowledge

- Combinational and sequential logic
- Flip-flops, setup and hold
- Clocking, resets and synchronous design
- Hardware description languages

# 3. Level classification

| Level | Capability |
|---|---|
| 1 Basic | Write synthesizable RTL and simulate a testbench |
| 2 Intermediate | Close timing at a target frequency; cross clock domains safely |
| 3 Advanced | Pipelining, resource/latency trade-offs, multi-clock architectures |
| 4 Expert | Architectures or flows adopted by others with measured results |

This skill is written at **level 2**.

# 4. Tools and dependencies

```
tools/timing.py    setup/hold slack and fmax from a data path
tests/test_timing.py
```

A hand calculation. It does not replace static timing analysis with real
constraints, cell delays and routing; it tells you whether the budget is close
before place-and-route does.

# 5. Engineering methodology

1. **Draw the clock domains** before writing RTL.
2. **Budget the data path**: launch clock-to-out, combinational logic, setup.
3. **Close setup and hold separately**; they pull in opposite directions.
4. **Cross domains with synchronisers or FIFOs**, never with raw signals.
5. **Simulate, then constrain, then measure on hardware**.

# 6. Practical implementation procedures

1. Compute the budget for a target period:

   ```sh
   python3 tools/timing.py analyze --period 10 --tco 1 --tcomb 4 --tsu 1 \
     --thold 0.5 --tcomb-min 2
   # setup slack +4.000  MET
   # hold slack  +2.500  MET
   # fmax        0.167 GHz
   ```

2. If setup fails, pipeline the long combinational path or reduce the period.
3. If hold fails, add delay or fix the skew; hold is not fixed by slowing the
   clock.
4. Add synchronisers for every signal crossing domains; use a FIFO for buses.
5. Write a self-checking testbench and run it before synthesis.
6. Run static timing analysis with the real constraints and report the worst path.

**Acceptance:** constraints written, setup and hold met after place-and-route,
CDC handled, testbench self-checking.

**Stop condition:** the target frequency needs more pipelining than the latency
budget allows — stop and renegotiate the architecture. **Rollback:** keep the last
bitstream that passed on hardware.

# 7. Common mistakes and debugging

| Symptom | Cause | Fix |
|---|---|---|
| Works in sim, fails on board | CDC or reset | synchronisers, reset release |
| Meets at 50 MHz, fails at 100 | long combinational path | pipeline, retime |
| Hold violation | skew or short path | fix skew, add delay |
| Latch inferred | incomplete assignment | default branch, full case |
| Resource blow-up | unintended multipliers | share, time-multiplex |
| Metastability | async input | two-flop synchroniser |
| Timing met, wrong data | CDC width mismatch | FIFO or handshake |

# 8. Real-world examples

A 100 MHz target is a 10 ns period. With 1 ns clock-to-out, 4 ns of logic and 1 ns
setup, the setup slack is 4 ns and the maximum frequency is 167 MHz:

```
fmax = 1 / (1 + 4 + 1) ns = 166.7 MHz
```

At a 6 ns period the same path has −1 ns slack and fails. The fix is not a faster
part in the first instance; it is splitting the 4 ns of logic with a pipeline
register, which costs one cycle of latency and buys the frequency.

## Clock domains

A signal crossing from 50 MHz to 100 MHz with no synchroniser will pass simulation
and fail in hardware, intermittently. Two flip-flops reduce metastability; a
handshake or FIFO is required when a bus must arrive intact.

# 9. Safety and reliability considerations

- Asynchronous resets need synchronised release.
- Every CDC needs a defined protocol; "it usually works" is metastability.
- Watch for unconstrained paths that timing analysis silently ignores.
- Validate on hardware at temperature and voltage extremes.

# 10. Assessment and validation

- `python3 -m unittest discover -s tests` passes.
- Given a path, the learner computes slack and states the fix.
- Static timing analysis reports no unconstrained paths and positive slack.

# 11. Sources and attribution

- Chu, *FPGA Prototyping by Verilog Examples* — practical RTL.
- Kilts, *Advanced FPGA Design* — timing and architecture.
- Xilinx/Intel timing closure guides — setup/hold and CDC.
- `el.digital-logic` — the logic being implemented.

# 12. Competency requirements for progression

- **L1:** synthesizable RTL and a testbench.
- **L2:** timing closure and safe CDC.
- **L3:** pipelining and resource/latency trade-offs.
- **L4:** architectures or flows with measured results.
