# Example: two homopolymers, one copolymer

```sh
python3 tools/polymer.py fox --w1 0.4 --tg1 373 --w2 0.6 --tg2 243
# Tg 282.4 K  (9.2 C)
```

Component A has Tg 100 °C, component B has Tg −30 °C. A naive linear average would
suggest about 22 °C; the Fox equation gives 9 °C, and that is the number that
decides whether a winter installation is glassy.

```sh
python3 tools/polymer.py dp --mn 100000 --monomer 104
# DP 961.5
```

Roughly a thousand repeat units — above the entanglement limit for polystyrene,
below it for some high-performance grades.

```sh
python3 tools/polymer.py crystallinity --rho 0.95 \
  --rho-amorphous 0.85 --rho-crystal 1.0
# crystallinity 70.2%
```

## The failure that follows

At 0 °C the copolymer in the first example is below its 9 °C Tg. Impact strength
falls by an order of magnitude over a few kelvin, and a part that passed a 20 °C
drop test shatters in a cold warehouse. The calculation predicted the risk; only a
test at temperature confirms the margin.

## Crystallinity is not a virtue

Higher crystallinity gives stiffness and barrier, and also more shrinkage and
lower clarity. A 70% crystalline grade and a 40% one are different products with
the same name on the family datasheet.
