# Example: the bound is not the answer

```sh
python3 tools/automation.py rms --tasks "2:1,5:1,10:1"
# utilisation 0.8000  bound 0.7798
# schedulable
```

The sufficient bound fails (0.8 > 0.7798), and the exact analysis passes. Rejecting
this design on the bound alone would discard a working system; accepting it on "it
runs on the bench" would hide how little margin remains.

A genuinely unschedulable set:

```sh
python3 tools/automation.py rms --tasks "1:0.7,2:0.7"
# utilisation 1.0500
# NOT schedulable
```

The second task cannot fit its 0.7 units around two releases of the first within
its 2-unit deadline. No priority assignment fixes an overloaded set; the work
content or the periods must change.

## Interlocks

A guard interlock that stops a motor when the door opens is not a normal input. If
a person can reach the hazard, it is a safety function with a required PL, a
hardwired path and a proof test. The schedule analysis above does not cover it —
different question, different evidence.
