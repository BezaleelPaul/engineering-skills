# Example: a watermark and two overlapping windows

```sh
python3 tools/stream.py watermark --max-event-time 100 --allowed-lateness 5
# watermark 95

python3 tools/stream.py late --event-time 90 --watermark 95
# late
```

An event at 90 arrives after the system believes it has seen everything before 95.
It is late by 5. Dropping it silently is the default that makes yesterday's report
change; counting it and routing it is a policy.

```sh
python3 tools/stream.py window --timestamp 17 --size 10 --slide 5
# windows [10,20), [15,25)
```

The event contributes to two windows. That is what a sliding window means, and it
is also why the same event appears twice in a naive "sum the windows" total.

```sh
python3 tools/stream.py lag --produced 10000 --consumed 9500 --rate 100
# lag 500  drain 5.0s
```

A 500-event lag draining at 100/s clears in five seconds — unless input keeps
arriving at more than 100/s, in which case the lag never clears and the number is
a symptom, not a backlog.

## The decision the tool cannot make

Whether five seconds of lateness is acceptable depends on the product. A billing
counter and a dashboard tile have different answers, and both are legitimate.
