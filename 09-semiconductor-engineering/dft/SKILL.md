---
name: dft
description: Make a chip testable and price the test - scan chains and ATPG, fault coverage, test time from flops and patterns, BIST and boundary scan, with a runnable calculator. Use when test time is over budget, when coverage is a number nobody trusts, or when a design has no path to observe a fault.
origin: Engineering-Intelligence/engineering-skills
---

# 1. Definition and objectives

Design for test adds observability and controllability so manufacturing defects
can be found. This skill computes the scan test time and the coverage, and treats
both as design constraints.

Taxonomy subdomain: `semi.dft` (prerequisites `semi.verification`,
`el.hardware-verification`).

# 2. Prerequisite knowledge

- Stuck-at and transition fault models
- Scan chains and test patterns
- ATPG and coverage
- BIST and boundary scan

# 3. Level classification

| Level | Capability |
|---|---|
| 1 Basic | Explain scan and why testability is designed in |
| 2 Intermediate | ATPG coverage, scan time, compression, BIST |
| 3 Advanced | Test architecture under cost and coverage constraints |
| 4 Expert | New DFT methods with measured escape reduction |

This skill is written at **level 2**.

# 4. Tools and dependencies

```
tools/dft.py    scan test time, fault coverage
tests/test_dft.py
```

Arithmetic for a scan architecture. It does not run ATPG; the tool prices the
configuration the ATPG tool produced.

# 5. Engineering methodology

1. **Choose the fault model** and the coverage target from the product.
2. **Design scan** early; adding it late costs area and time.
3. **Size chains and compression** to meet the test-time budget.
4. **Add BIST** for memories and high-volume blocks.
5. **Measure escape rate**, not only coverage.

# 6. Practical implementation procedures

1. Compute test time:

   ```sh
   python3 tools/dft.py scan --flops 10000 --chains 100 \
     --shift-freq 50000000 --patterns 1000
   # test time 2.02 ms  (101 cycles/pattern)
   ```

2. Compute coverage:

   ```sh
   python3 tools/dft.py coverage --detected 9800 --total 10000
   # coverage 98.00%  undetected 200
   ```

3. If time is over budget, add chains or compression before cutting patterns.
4. Check that the undetected faults are not the likely defects.
5. Add memory BIST and boundary scan for board test.
6. Correlate coverage with field escapes over time.

**Acceptance:** coverage target met, test time within budget, BIST and boundary
scan as required.

**Stop condition:** the undetected faults are the dominant defect mechanism — stop
and add a test or a design-for-test feature. **Rollback:** keep the previous test
configuration until the new one is correlated.

# 7. Common mistakes and debugging

| Symptom | Cause | Fix |
|---|---|---|
| Test time over budget | too few chains or patterns | chain count, compression |
| Coverage plateau | untestable logic | add test points |
| Escapes despite high coverage | wrong fault model | add transition/delay tests |
| Scan chain shifts fail | clock or hold issue | scan timing check |
| Area over budget | scan overhead | share flops, compress |
| Board test misses | no boundary scan | JTAG |

# 8. Real-world examples

10,000 flops in 100 chains at 50 MHz with 1,000 patterns take
`1000 × 101 / 50e6 ≈ 2.0 ms`. Doubling the chains halves the shift cycles;
doubling the patterns doubles the time. The test budget is a design parameter, not
an afterthought.

98% stuck-at coverage leaves 200 of 10,000 faults undetected. Whether that is
acceptable depends on whether those 200 are in the logic that actually fails — which
is why coverage is correlated with field returns, not celebrated in isolation.

# 9. Safety and reliability considerations

- Safety-related logic needs a diagnostic test, not only manufacturing coverage.
- Test modes can create unsafe states; interlock them.
- Boundary scan can access board nets; protect it.
- Test time is a cost and a thermal load in production.

# 10. Assessment and validation

- `python3 -m unittest discover -s tests` passes.
- Given a configuration, the learner computes test time and coverage.
- Field escapes are compared with the coverage estimate.

# 11. Sources and attribution

- Bushnell & Agrawal, *Essentials of Electronic Testing*.
- Abramovici, Breuer & Friedman, *Digital Systems Testing and Testable Design*.
- `semi.verification` — functional verification.
- `el.hardware-verification` — the board-level view.

# 12. Competency requirements for progression

- **L1:** scan and testability.
- **L2:** ATPG coverage, test time, BIST.
- **L3:** DFT architecture under constraints.
- **L4:** new methods with measured escape reduction.
