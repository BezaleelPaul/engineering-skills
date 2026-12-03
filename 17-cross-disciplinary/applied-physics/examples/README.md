# Example: rack power and cooling

A 12 V rail delivers 20 A to one rack; the room has 10 racks.

```sh
python3 tools/quantities.py check "V*A" "W"
# MATCH

python3 tools/quantities.py convert 2.4 kW J/s
# 2.4 kW = 2400 J/s
```

Energy over 24 hours:

```sh
python3 tools/quantities.py convert 2400 W J/s
python3 tools/quantities.py convert 57.6 kWh J
# 57.6 kWh = 207360000 J
```

Interpretation: 2.4 kW of electrical input becomes ~2.4 kW of heat inside the
room (minus whatever leaves as light or network traffic). A cooling system sized
for less than that will lose the room regardless of how good the server is.

## Seeded error exercise

Claim: "10 racks × 12 V × 20 A = 2.4 kWh per hour".

The arithmetic is 2400, but the unit is wrong: `V·A = W`, and `W × h = Wh`.
`check "V*A" "W"` proves the first part; the second part is the energy/power
distinction. Correct statement: 2.4 kW, i.e. 2.4 kWh per hour.
