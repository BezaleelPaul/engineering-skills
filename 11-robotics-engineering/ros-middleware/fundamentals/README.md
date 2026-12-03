# Fundamentals

## Requested versus offered

Every endpoint has a QoS profile. A connection forms only when the publisher's
offer is at least as strong as the subscriber's request. Both sides can be
"valid" and still never connect.

| Policy | Stronger offer | Weak request it satisfies |
|---|---|---|
| reliability | `reliable` | `reliable`, `best_effort` |
| durability | `transient_local` | `transient_local`, `volatile` |
| liveliness | `manual_by_topic` | any weaker kind |
| deadline | shorter period | longer requested period |

## Reliability

`best_effort` may drop samples; `reliable` retries. Cameras and LiDAR commonly
use `best_effort`; commands and maps usually use `reliable`.

## Durability

`volatile` only delivers to subscribers present at publish time.
`transient_local` retains the last sample(s) for late joiners — the usual choice
for maps, parameters and robot descriptions.

## Deadline and liveliness

A deadline is a promise about cadence; missing it raises an event. Liveliness
detects a dead publisher without waiting for a timeout. Both are contracts, and
the subscriber's request must be satisfiable by the publisher's offer.

## Executors

A single-threaded executor runs callbacks one at a time. One blocking callback
stops every other callback in its group. Use callback groups and multiple
executors when concurrency is required, and keep the control loop off the
general executor.

## Discovery

DDS discovers peers by multicast within a domain. Different `ROS_DOMAIN_ID`s or
blocked multicast look like "the node isn't running".
