# Fundamentals

## Flow

```
synthesis → floorplan → placement → CTS → routing → signoff
```

Each step constrains the next. A floorplan that ignores the memory placement cannot
be saved by the router.

## Core area

```
area = gates × gate_area / utilisation
```

Utilisation below ~50% wastes area; above ~85% routing congests. The target is a
balance, not a maximum.

## Wire delay

```
R = r × L, C = c × L
delay ≈ 0.69 R C
```

Both scale with length, so delay grows with `L²`. Long wires cost quadratically,
which is why buffering and placement beat routing tricks.

## Timing

Setup: data must arrive before the capture edge. Hold: it must not arrive too
early. Slack is the margin; negative slack is a failure.

## Clock tree

CTS distributes the clock with bounded skew and insertion delay. Useful skew can
buy setup at the cost of hold margin.

## Power grid

IR drop and electromigration set the strap width and density. Decap supplies charge
for switching transients.

## Congestion

Routing resources are finite per layer. Placement that clusters logic creates
congestion; spreading costs area and buys routability.

## Signoff

Extraction with parasitics, timing at all corners, DRC, LVS and ERC. Closure is the
intersection of all checks, not the best one.
