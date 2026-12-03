# Fundamentals

## Thrust

```
F = ṁ (Ve − V0)
```

Mass flow times the velocity change. Static thrust has `V0 = 0`; at cruise, the
incoming momentum reduces the thrust for the same jet.

## Propulsive efficiency

```
η_p = 2 V0 / (Ve + V0)
```

Efficient when the jet velocity is close to the flight velocity — the reason for
high bypass and large propellers at low speed.

## Specific fuel consumption

```
TSFC = ṁ_f / F
```

Lower is better. It is the mission-level comparand, not thrust alone.

## Brayton cycle

```
η_thermal = 1 − rp^(−(γ−1)/γ)
```

Ideal efficiency rises with pressure ratio and is bounded by turbine temperature.
Real efficiency is lower through component losses.

## Bypass

A high-bypass turbofan accelerates a large mass to a moderate velocity; a turbojet
accelerates a small mass to a high velocity. For the same thrust, the high-bypass
engine wastes less kinetic energy in the jet.

## Rocket equation

```
Δv = Isp g0 ln(m0/mf)
```

The same momentum argument with changing mass. Most of a rocket's mass is propellant
because the logarithm is unforgiving.

## Component matching

The compressor, combustor, turbine and nozzle must operate on a common operating
line. Off-design points are where surge and flameout live.

## Efficiency chain

Overall efficiency = thermal × propulsive × transmission. Improving one while
worsening another is a common way to lose the mission.
