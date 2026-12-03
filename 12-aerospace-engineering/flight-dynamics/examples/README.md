# Example: the turn costs lift

```sh
python3 tools/flight.py turn --v 100 --bank 60
# load factor 2.000  radius 588.7 m
```

A 60° bank doubles the lift required and halves the turn radius compared with a
shallower bank. The structural load is now 2 g, and the stall speed is 41% higher.

```sh
python3 tools/flight.py climb --thrust 20000 --drag 15000 --v 100 --weight 50000
# ROC 10.00 m/s  excess power 500000 W
```

Five kilonewtons of excess thrust at 100 m/s is 500 kW, which lifts 50 kN of
aircraft at 10 m/s. Double the drag and the climb rate disappears.

## The envelope

A turn at 60° and 100 m/s is benign for a transport; the same load factor at a high
speed can exceed the manoeuvre limit. The V-n diagram is the authority, not the
turn equation alone.
