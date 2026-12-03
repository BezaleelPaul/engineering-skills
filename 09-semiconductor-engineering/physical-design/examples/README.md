# Example: area and the quadratic wire

```sh
python3 tools/physical.py area --gates 1000000 --gate-area 1.0 --utilization 0.7
# core 1428571 um2  side 1195 um
```

A million gates at 1 µm² with 70% utilisation is a 1.2 mm square. At 50% utilisation
it is 1.4 mm — the floorplan decision precedes every timing decision.

```sh
python3 tools/physical.py wire --length 1000 --r-per-um 0.1 --c-per-um 0.2
# R 100.0 ohm  C 200.0 fF  delay 13.80 ps
```

One millimetre costs 13.8 ps. Two millimetres cost 55 ps, not 27.6, because RC
grows with length squared. That is why a long high-fanout net can consume a fifth
of a gigahertz period and why pipeline registers are cheaper than heroic routing.

## Signoff is an intersection

Timing at the typical corner, DRC clean and LVS clean still fail if the slow corner
or the IR drop was not checked. Closure is the intersection of all the reports, and
the weakest one decides.
