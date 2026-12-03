# References

- Callister & Rethwisch, *Materials Science and Engineering* — polymer structure.
- Osswald & Menges, *Materials Science of Polymers for Engineers* — processing.
- Fox (1956) — copolymer glass transition.
- `mat.phase-thermodynamics` — transitions and phase behaviour.
- `mat.mechanical-behavior` — fatigue and failure of polymers.

## Tool limits

`polymer.py` computes DP, a two-component Fox Tg and crystallinity from density. It
does not model molecular-weight distribution, fillers, orientation, moisture or
viscoelastic spectra. Those decide real performance; the tool explains the trend
and catches the common "average the Tg" error.
