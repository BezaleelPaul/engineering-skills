# Example: the silent topic

A 30 Hz camera publishes `best_effort`, `volatile`. The perception node subscribes
with ROS defaults (`reliable`, `volatile`). `ros2 topic list` shows the topic and
`ros2 topic info` shows one publisher and one subscriber, but `ros2 topic echo`
prints nothing.

```sh
python3 tools/qos.py check --pub-reliability best_effort --sub-reliability reliable
# incompatible
#   - publisher offers best_effort but subscriber requests reliable
```

## Two valid fixes

- Change the subscriber to `best_effort`: correct when dropping a frame is fine.
- Change the publisher to `reliable`: correct only if the network and rate can
  sustain it; otherwise it just moves the failure.

The contract decides, not whichever change is smaller.

## Late joiner

A planner that starts after the map publisher receives nothing with `volatile`.
Publishing `transient_local` with depth 1 sends the current map on join:

```sh
python3 tools/qos.py check --pub-durability volatile --sub-durability transient_local
# incompatible
#   - publisher offers volatile durability but subscriber requests transient_local
```

`ros2 topic echo` has its own QoS; use `--qos-reliability best_effort` when
inspecting a best-effort stream, or it will look empty too.
