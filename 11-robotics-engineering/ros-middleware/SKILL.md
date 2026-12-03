---
name: ros-middleware
description: Wire ROS 2 nodes so they actually talk - QoS compatibility (reliability, durability, deadline, liveliness), executor and callback-group design, lifecycle nodes and launch files, with a runnable QoS checker. Use when a topic connects but delivers nothing, when a node starves its own callbacks, or when designing a multi-node robot system.
origin: Engineering-Intelligence/engineering-skills
---

# 1. Definition and objectives

ROS 2 is a middleware, and most "it doesn't work" reports are middleware
misconfigurations: a QoS pair that is silently incompatible, a single-threaded
executor blocked by one callback, or a launch file that starts nodes in the wrong
order. This skill makes those failure modes checkable.

Taxonomy subdomain: `rob.ros-middleware` (prerequisites `sys.linux-administration`,
`cs.concurrency`).

# 2. Prerequisite knowledge

- Processes, threads, executors and callback groups
- Pub/sub and service/action patterns
- Linux processes, permissions and networking
- DDS concepts: QoS, discovery, domains

# 3. Level classification

| Level | Capability |
|---|---|
| 1 Basic | Build a package, run two nodes, echo a topic |
| 2 Intermediate | Choose QoS per topic, structure executors, write launch files |
| 3 Advanced | Lifecycle management, composition, real-time and multi-robot |
| 4 Expert | Middleware-level changes or frameworks adopted by others |

This skill is written at **level 2**.

# 4. Tools and dependencies

```
tools/qos.py    publisher/subscriber QoS compatibility check
tests/test_qos.py
```

Static compatibility. It does not inspect a live graph; use `ros2 topic info
--verbose` to read the endpoints, then check the pair.

# 5. Engineering methodology

1. **Decide the data contract first**: rate, latency, loss tolerance, late-joiner
   needs. QoS follows from those, not from a copied example.
2. **Match QoS deliberately**: the publisher's offer must be at least as strong
   as the subscriber's request.
3. **Keep callbacks short**; move work to a separate callback group or executor.
4. **Make startup order explicit** in the launch file, or use lifecycle nodes.
5. **Verify with the graph**, not with the code: `ros2 topic hz`, `ros2 topic
   info --verbose`, `ros2 node info`.

# 6. Practical implementation procedures

1. Write the topic contract: rate, deadline, durability, loss tolerance.
2. Check the pair:

   ```sh
   python3 tools/qos.py check --pub-reliability best_effort --sub-reliability reliable
   # incompatible
   #   - publisher offers best_effort but subscriber requests reliable
   ```

3. A sensor stream usually wants `best_effort` + `volatile`; a map or a
   configuration topic wants `reliable` + `transient_local` so late joiners get
   the last value.
4. Assign callback groups; keep blocking work off the executor's critical path.
5. Verify on the live graph:

   ```sh
   ros2 topic info /scan --verbose
   ros2 topic hz /scan
   ```

6. Record the QoS profile and the measured rate in the package documentation.

**Acceptance:** every topic pair is compatible, measured rate matches the
contract, and a late joiner receives the retained message where required.

**Stop condition:** a required deadline cannot be met by the middleware or the
network — stop and change the architecture, not the timeout. **Rollback:** keep
the previous QoS profile until the new one is measured on the graph.

# 7. Common mistakes and debugging

| Symptom | Cause | Fix |
|---|---|---|
| Topic exists, no data | QoS incompatibility | check reliability/durability pair |
| Late joiner gets nothing | `volatile` publisher | `transient_local` if a last value is needed |
| One node freezes others | blocking callback in a shared executor | separate callback group/executor |
| Messages queue and lag | queue too deep under load | smaller depth, drop old data |
| Works with `ros2 topic echo` | echo uses different QoS | `--qos-reliability best_effort` to match |
| Deadline warnings | publisher slower than the contract | measure rate, fix the source |
| Node can't find another | domain ID or discovery config | same `ROS_DOMAIN_ID`, check multicast |

# 8. Real-world examples

A camera publishes at 30 Hz with `best_effort`, `volatile`, depth 5. A perception
node subscribes with the default `reliable` profile. The topic shows publishers
and subscribers, but no messages arrive — the pair is incompatible.

```sh
python3 tools/qos.py check --pub-reliability best_effort --sub-reliability reliable
# incompatible: publisher offers best_effort but subscriber requests reliable
```

Fixing the subscriber to `best_effort` connects it immediately. For a map topic,
the correct fix is the opposite: publish `transient_local` so a late-joining
planner gets the current map without waiting for a republish.

# 9. Safety and reliability considerations

- QoS mismatch is silent; add a startup check that endpoints exist and rates are
  non-zero.
- A `best_effort` safety-critical channel can drop the one message that mattered;
  choose reliability from the hazard analysis.
- Executor starvation looks like a dead node; monitor heartbeat topics.
- Lifecycle nodes make startup and shutdown explicit, which matters for actuators.

# 10. Assessment and validation

- `python3 -m unittest discover -s tests` passes.
- Given a topic contract, the learner chooses QoS and justifies it.
- The live graph shows the expected rate and a late joiner receives retained data.

# 11. Sources and attribution

- ROS 2 Documentation, *About QoS settings* — reliability, durability, deadline.
- OMG DDS specification — requested/offered compatibility.
- `sys.linux-administration` — process and network operation.
- `cs.concurrency` — executors and callback groups.

# 12. Competency requirements for progression

- **L1:** build, run and inspect two nodes.
- **L2:** deliberate QoS, executor structure, launch files, graph verification.
- **L3:** lifecycle, composition and multi-robot middleware.
- **L4:** middleware-level contributions.
