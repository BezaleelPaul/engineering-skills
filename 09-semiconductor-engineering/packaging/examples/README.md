# Example: geometry is reliability

```sh
python3 tools/package.py solder --length 10 --dalpha 12e-6 --dt 100 --height 0.5
# strain 0.02400  cycles 156
```

A 10 mm die with 12 ppm/K mismatch over a 100 K cycle and a 0.5 mm joint reaches a
shear strain of 0.024. Coffin-Manson predicts about 156 cycles — an order of
magnitude short of a 1,000-cycle target.

## What changes the number

| Change | Effect |
|---|---|
| die edge 10 → 5 mm | strain halves, life ×~4.8 |
| joint height 0.5 → 1.0 mm | strain halves, life ×~4.8 |
| underfill | redistributes strain, life up |
| smaller ΔT | proportional |

Doubling the joint height is often easier than halving the die, which is why
package standoff and underfill are reliability decisions.

## The thermal side

A package with `θjc = 0.5 K/W` at 30 W adds 15 K to the junction before the heat
sink is counted. The mechanical and thermal budgets share the same stack, and
improving one can worsen the other.
