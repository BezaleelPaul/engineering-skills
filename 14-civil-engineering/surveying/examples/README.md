# Example: an open traverse and a closed one

```sh
python3 tools/survey.py traverse --legs "100:45,150:135"
# dE 176.777  dN -35.355  closure 180.278
```

Two legs from the start: 100 m north-east, then 150 m south-east. The endpoint is
176.8 m east and 35.4 m south of the start — an open traverse, and the closure is
the distance between the endpoints.

A closed loop:

```sh
python3 tools/survey.py traverse --legs "100:0,100:90,100:180,100:270"
# dE 0.000  dN 0.000  closure 0.000
```

The square closes exactly in ideal arithmetic. In the field the small residual is
the misclosure; its ratio to the perimeter is the precision.

## What a closure does not tell you

A traverse can close and still be wrong if two errors cancel. The closure is a
necessary check, not a proof; an independent check shot is the second.
