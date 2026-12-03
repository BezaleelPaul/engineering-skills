# Fundamentals

## Torque and power

```
P = T · ω        ω = 2π · rpm / 60
```

At constant power, torque falls as speed rises — the reason gearboxes exist.

## Power balance

```
η = P_out / P_in
P_loss = P_in − P_out
```

Losses are copper (`I²R`), core, friction and windage. They become heat, and heat
sets the continuous rating.

## Gearboxes

```
motor_speed  = load_speed × ratio
motor_torque = load_torque / (ratio × η_gear)
```

A gearbox multiplies torque but adds loss and backlash.

## Machine types

| Type | Character | Control |
|---|---|---|
| DC brushed | simple, brushes wear | voltage/PWM |
| induction | rugged, line or inverter fed | V/f or FOC |
| BLDC/PMSM | efficient, high density | FOC with position feedback |

## Thermal

Continuous torque is thermally limited; peak torque is magnetically limited. A
short overload is fine if the thermal time constant allows it, but the winding
temperature is the constraint, not the datasheet peak.

## Low-speed operation

At low speed the back-EMF is low, current is high for the same torque, and cooling
from the shaft-mounted fan is weak. This is the classic overheating corner.
