# Example: life and the required rating

A 30 kN bearing under a 5 kN equivalent load at 1500 rpm:

```sh
python3 tools/bearing.py life --c 30000 --p 5000 --speed 1500
# C/P        6.000
# L10        216.0 million revolutions
# L10h       2400 hours
```

For a 20 000-hour target:

```sh
python3 tools/bearing.py required --life 20000 --p 5000 --speed 1500
# required C 60822 N for 20000 h
```

## The cube is the story

| Load | Life |
|---|---|
| 5 kN | 2400 h |
| 10 kN | 300 h |
| 15 kN | 89 h |

A 3× load error is a 27× life error. If the duty cycle includes a shock that
briefly triples the load, the catalogue life is irrelevant unless the shock is
averaged or the static rating is checked.

## Roller instead of ball

At the same rating and load, the 10/3 exponent gives a longer life. That is why
roller bearings carry heavier loads — and why using the ball exponent on a roller
bearing understates its life, sometimes by a factor of two.
