# Fundamentals

## Inductance relations

```
V = L di/dt
E = ½ L I²
B = L I / (N A)
```

`B` is the flux density in the core; `N` turns, `A` effective core area.

## Buck inductor

```
D = Vout / Vin
ΔI = (Vin − Vout) D / (L f)
I_peak = Iout + ΔI/2
```

Choose ripple `ΔI/Iout` around 0.2–0.4. Higher ripple means a smaller inductor but
more core and conduction loss.

## Saturation

Ferrite saturates around 0.3–0.4 T at 25 °C and less when hot. Exceeding it drops
inductance abruptly and the current rises without limit.

**Always check B at peak current, at the worst temperature.**

## Core loss

Core loss grows with frequency and flux swing. A core that is fine at 100 kHz can
overheat at 500 kHz with the same ripple.

## Winding loss

`P = I_rms² · R_dc` plus skin/proximity effects at high frequency. RMS current for
a triangular ripple is approximately `√(Iout² + ΔI²/12)`.
