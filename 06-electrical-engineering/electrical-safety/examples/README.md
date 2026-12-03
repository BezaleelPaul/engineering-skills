# Example: why "low voltage" is not safe

```sh
python3 tools/shock.py current --voltage 120 --resistance 1000
# 120.00 mA through the body
# severe: defibrillation required
# Educational estimate only; not a safety assessment.
```

120 V is not a "safe" voltage. The threshold table is approximate; the conclusion
is not: current, path and duration decide the injury.

## Fault current and clearing time

```sh
python3 tools/shock.py fault --voltage 230 --impedance 0.5
# fault current  460.0 A
```

460 A available means the protective device must clear quickly. Arc-flash energy
is proportional to clearing time; a slow breaker turns a small fault into a
serious incident.

## What this does not do

It does not compute arc-flash incident energy, select a PPE category, or certify a
procedure. Those need NFPA 70E tables, IEEE 1584 calculations and a qualified
person.
