# Fundamentals

## Failure modes

| Mode | Driver | Check |
|---|---|---|
| static yield | peak stress | σ ≤ σ_y / FoS |
| fatigue | cyclic stress, cycles | damage or S-N life |
| creep | stress at high T over time | creep strain/life |
| fracture | crack + toughness | K_I ≤ K_IC |
| buckling | compressive load, geometry | Euler/johnson |

## Basquin relation

```
σ_a = σ_f' (2N)^b        N = 0.5 (σ_a/σ_f')^(1/b)
```

`b` is negative (typically −0.05 to −0.12). Doubling amplitude cuts life by more
than half.

## Endurance limit

Steels often show a stress below which life is effectively infinite; aluminium
does not. Assuming an endurance limit for a material that lacks one is a classic
error.

## Miner's rule

```
D = Σ n_i / N_i        failure when D ≥ 1
```

It ignores sequence and interaction. Use it for screening spectra, with a design
factor, not as a certificate.

## Mean stress

Tensile mean stress reduces allowable amplitude. Apply Goodman, Soderberg or
Gerber before using a fully reversed S-N curve.

## Creep

Above roughly 0.4 Tm, time-dependent deformation matters; a fatigue-only check is
incomplete.
