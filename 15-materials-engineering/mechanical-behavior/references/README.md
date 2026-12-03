# References

- Shigley, *Mechanical Engineering Design* — fatigue, endurance, Miner, mean
  stress corrections.
- Callister & Rethwisch, *Materials Science and Engineering* — mechanical
  behaviour and failure modes.
- ASTM E466/E739 — fatigue testing and statistical analysis.
- `mech.materials-mechanics` — the design-side application.

## Tool limits

`fatigue.py` implements Basquin and Palmgren–Miner. It does not model mean
stress, notches, surface finish, creep or crack growth; those corrections must be
applied before using the result.
