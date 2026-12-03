# Fundamentals

## Process selection

| Process | Quantity | Strength | Limitation |
|---|---|---|---|
| machining | low–medium | accuracy, flexibility | cost per part, tool access |
| casting | medium–high | complex shape, cheap at volume | porosity, draft, finish |
| sheet metal | medium–high | fast, cheap | uniform thickness, bends |
| additive | low | complexity is free | anisotropy, post-processing |
| injection moulding | high | cycle time, repeatability | tool cost, wall uniformity |

Choose by quantity and geometry first; tolerance and finish narrow the choice.

## DFM rules that pay

- Minimum internal radius = cutter radius; deeper pockets need larger tools.
- Uniform wall thickness in castings and mouldings; thick sections shrink.
- Avoid deep, narrow features; they need long, thin tools that deflect.
- Design for the datum: features that locate the part should be machined in one
  setup.
- Standard holes, threads and stock sizes cost less than custom ones.

## Tolerance stack-up

Worst case:

```
T_wc = Σ |t_i|
```

Statistical (independent, centred):

```
T_rss = √(Σ t_i²)
```

Worst case is the guarantee; RSS is the distribution. The gap between them is
where production failures live when the process is not controlled.

## Fits

| Fit | Condition | Use |
|---|---|---|
| clearance | hole > shaft always | sliding, rotation |
| transition | either, small interference | location, light press |
| interference | shaft > hole always | torque transmission |

The fit is defined by the tolerance zones, not by a single nominal size.

## Surface finish

`Ra` matters for sealing, sliding wear, fatigue and coating adhesion. A blanket
`Ra 0.8` on a whole part multiplies cost for features that do not need it.

## Capability

A statistical stack-up is only valid if the process is capable:
`Cp = (USL − LSL) / (6σ)` and `Cpk` accounts for centring. Without measured
capability, the RSS number is an assumption.
