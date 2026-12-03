---
name: avionics
description: Build airborne electronics that can be certified - development assurance levels, bus bandwidth and ARINC/AFDX links, partitioning and redundancy, timing determinism, and evidence, with a runnable calculator. Use when a function's criticality must map to a process, when a bus is near saturation, or when two functions share a processor.
origin: Engineering-Intelligence/engineering-skills
---

# 1. Definition and objectives

Avionics is embedded systems with a certification burden. This skill maps a failure
effect to a development assurance level and sizes the data links, so the process and
the architecture follow the hazard.

Taxonomy subdomain: `aero.avionics` (prerequisites `el.embedded-c`,
`sys.networking`).

# 2. Prerequisite knowledge

- Embedded C and real-time systems
- Data buses and protocols
- Redundancy and fault tolerance
- Software assurance processes

# 3. Level classification

| Level | Capability |
|---|---|
| 1 Basic | Explain DAL and a data bus |
| 2 Intermediate | Map effects to DAL; size a bus; partition functions |
| 3 Advanced | IMA architecture, timing analysis, certification evidence |
| 4 Expert | Avionics architectures or processes with measured assurance |

This skill is written at **level 2**.

# 4. Tools and dependencies

```
tools/avionics.py    DAL mapping, bus utilisation
tests/test_avionics.py
```

Two first-order rules. Real certification needs the full process (ARP4754A,
DO-178C, DO-254) and the evidence; the tool makes the mapping and the load explicit.

# 5. Engineering methodology

1. **Classify each function's failure effect** and derive the DAL.
2. **Allocate the DAL to software and hardware**.
3. **Size the buses** with headroom, not to saturation.
4. **Partition** functions so a lower-DAL function cannot corrupt a higher one.
5. **Prove timing** with worst-case analysis, not average load.

# 6. Practical implementation procedures

1. Map the effect:

   ```sh
   python3 tools/avionics.py dal --effect catastrophic
   # DAL A  (catastrophic)
   ```

2. Check bus load:

   ```sh
   python3 tools/avionics.py bus --bits-per-frame 64 --frames-per-second 100 \
     --bandwidth 100000
   # utilisation 6.4%
   ```

3. Keep utilisation below about 80% including the worst-case burst.
4. Partition memory, time and I/O; verify no shared resource defeats it.
5. Do a worst-case timing analysis of every periodic task.
6. Collect evidence: requirements, tests, coverage, reviews.

**Acceptance:** DAL mapped, bus load with headroom, partitioning and timing
verified.

**Stop condition:** a function's DAL is higher than its process can support — stop
and change the architecture or the process. **Rollback:** keep the previous
certified configuration.

# 7. Common mistakes and debugging

| Symptom | Cause | Fix |
|---|---|---|
| DAL guessed from habit | effect not analysed | safety assessment first |
| Bus saturates in burst | average load measured | worst-case rate |
| Partition leak | shared memory or CPU | MMU, time partitioning |
| Timing misses | average case | worst-case analysis |
| Evidence missing | process after the fact | plan with the design |
| Redundancy defeated | common cause | independence analysis |

# 8. Real-world examples

A catastrophic effect maps to DAL A, which drives the most rigorous software
process. A minor effect maps to DAL D. The difference is not the code; it is the
evidence required around it.

A 64-bit frame at 100 frames/s on a 100 kbit/s link is 6.4% utilisation — comfortable.
At 1,000 frames/s it is 64%, and a burst can exceed the link. The worst-case rate,
not the average, decides.

# 9. Safety and reliability considerations

- Independence is the core of redundancy; common cause defeats it.
- Partitioning must be enforced by hardware and verified.
- Timing must be analysed, not observed.
- Evidence is part of the product; without it, the software is not certifiable.

# 10. Assessment and validation

- `python3 -m unittest discover -s tests` passes.
- Given a function, the learner derives the DAL and sizes the bus.
- Reviews and tests demonstrate the process was followed.

# 11. Sources and attribution

- ARP4754A — development of civil aircraft systems.
- DO-178C — airborne software.
- `el.embedded-c` — the code.
- `sys.networking` — the links.

# 12. Competency requirements for progression

- **L1:** DAL and bus basics.
- **L2:** mapping, sizing, partitioning, timing.
- **L3:** IMA and certification evidence.
- **L4:** architectures with measured assurance.
