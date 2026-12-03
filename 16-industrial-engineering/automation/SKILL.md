---
name: automation
description: Make a control system meet its deadlines - PLC scan cycles, rate-monotonic scheduling and response-time analysis, interlocks and safety functions, and industrial networks, with a runnable schedulability checker. Use when a control loop misses its period, when adding a task destabilises an existing one, or when an interlock must be proven rather than assumed.
origin: Engineering-Intelligence/engineering-skills
---

# 1. Definition and objectives

Automation is a set of periodic tasks with deadlines plus a set of interlocks that
must never fail. This skill checks schedulability and treats the interlock as a
safety function with a required integrity.

Taxonomy subdomain: `ind.automation` (prerequisites `el.microcontrollers`,
`sys.linux-administration`).

# 2. Prerequisite knowledge

- PLC scan cycle and I/O update
- Periodic tasks and deadlines
- Real-time scheduling
- Safety functions and interlocks

# 3. Level classification

| Level | Capability |
|---|---|
| 1 Basic | Read a ladder program and explain the scan cycle |
| 2 Intermediate | Check task schedulability; design interlocks and alarms |
| 3 Advanced | Deterministic networks, redundancy, safety-rated systems |
| 4 Expert | Control architectures with measured availability and safety |

This skill is written at **level 2**.

# 4. Tools and dependencies

```
tools/automation.py    utilisation, RMS bound and exact response-time analysis
tests/test_automation.py
```

Periodic task analysis. It does not model jitter, blocking from shared resources or
network delays; the procedure includes them, and `xd.mechatronics` budgets the loop.

# 5. Engineering methodology

1. **List the tasks** with period, worst-case execution and deadline.
2. **Check utilisation** against the rate-monotonic bound.
3. **Run exact response-time analysis**; the bound is sufficient, not necessary.
4. **Design the interlock** from the hazard, not from the drawing.
5. **Test the failure**, not just the normal sequence.

# 6. Practical implementation procedures

1. Compute utilisation and the bound:

   ```sh
   python3 tools/automation.py rms --tasks "2:1,5:1,10:1"
   # utilisation 0.8000  bound 0.7798
   # schedulable
   ```

2. The bound fails but the exact analysis passes; report both, because the exact
   result is the decision and the bound is the quick screen.
3. For each interlock, write the hazard, the required performance level and the
   test (see `robot-safety`).
4. Keep safety functions independent of the standard control program.
5. Verify I/O update time and network latency against the period.
6. Commission with a fault test: removed sensor, welded relay, lost network.

**Acceptance:** tasks and deadlines stated, schedulability shown, interlocks
specified and tested, network latency measured.

**Stop condition:** the task set is unschedulable at the required periods — stop
and change the architecture; a faster CPU alone may not fix blocking. **Rollback:**
keep the previous program and its test record.

# 7. Common mistakes and debugging

| Symptom | Cause | Fix |
|---|---|---|
| Loop misses period occasionally | jitter, blocking | measure worst case, isolate |
| Adding a task breaks another | utilisation over the limit | response-time analysis |
| Interlock bypassed in manual | safety in software only | hardwired/rated safety function |
| Alarm flood | every condition an alarm | prioritise and suppress |
| Network delay kills determinism | non-deterministic protocol | deterministic bus, budget |
| Works on bench, fails on site | I/O and grounding | commissioning test |

# 8. Real-world examples

Three tasks `(2,1), (5,1), (10,1)` have utilisation 0.8, above the three-task RMS
bound of 0.7798. The bound says "cannot guarantee", but exact response-time
analysis shows all deadlines met. Reporting only the bound would reject a
schedulable design; reporting only "it works on the bench" would hide the margin.

A fourth task added at 1 ms period can push a previously safe set over the limit.
That is why the analysis is re-run whenever the task set changes, not only at
design time.

# 9. Safety and reliability considerations

- Safety functions are not ordinary control logic; they need a performance level.
- A watchdog must stop the machine, not restart it.
- Manual mode is where interlocks get bypassed; design it explicitly.
- Test the failure modes at commissioning and after every change.

# 10. Assessment and validation

- `python3 -m unittest discover -s tests` passes.
- Given a task set, the learner computes utilisation and response times.
- Each interlock has a hazard, a rating and a test record.

# 11. Sources and attribution

- Liu & Layland (1973), *Scheduling Algorithms for Multiprogramming in a Hard-Real-Time Environment*.
- Joseph & Pandya (1986), *Finding Response Times in a Real-Time System*.
- `robot-safety` — performance levels and validation.
- `xd.mechatronics` — the loop latency budget.

# 12. Competency requirements for progression

- **L1:** scan cycle and ladder logic.
- **L2:** schedulability, interlocks, alarms.
- **L3:** deterministic networks and redundancy.
- **L4:** architectures with measured safety and availability.
