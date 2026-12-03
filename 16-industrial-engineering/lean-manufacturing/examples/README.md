# Example: takt, balance, OEE

```sh
python3 tools/lean.py takt --available-min 480 --demand 240
# takt 2.000 min/unit
```

Every station must complete its work in two minutes. That is the requirement the
line is designed against.

```sh
python3 tools/lean.py balance --tasks "5,3,4,2" --takt 6
# stations 3  idle 4.00 min  loss 22.2%
```

Three stations, 18 minutes of capacity for 14 minutes of work. The 5-minute task
is the reason: it sits alone in its station while the others pair up.

```sh
python3 tools/lean.py oee --availability 0.9 --performance 0.95 --quality 0.98
# OEE 83.79%
```

Multiply, don't average. Improving quality from 98% to 99% adds 0.86 points;
improving availability from 90% to 95% adds 4.66. The decomposition says where the
next hour of work pays.

## Why balancing is not sorting

Resequencing `[5,3,4,2]` changes which tasks pair, not how many stations are
needed, because the 5-minute task still cannot share a 6-minute takt with anything
longer than 1 minute. The lever is the work content: split the 5 into 3 + 2 and the
line may fit in two stations. That is an engineering change, not a scheduling one.
