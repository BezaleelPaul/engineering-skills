# Example: water decides the cement

```sh
python3 tools/materials.py mix --water 180 --wc 0.5
# cement 360 kg/m3  paste 540
```

180 kg of water at a 0.5 ratio needs 360 kg of cement. At 0.4 it needs 450 kg — a
stronger, less permeable mix, and a hotter, more shrinkage-prone one.

## Grading

```sh
python3 tools/materials.py fm --retained "0,10,30,60,85,98"
# fineness modulus ...
```

The fineness modulus summarises the grading in one number. A fine aggregate around
2.5–3.0 and a coarse around 6–7 blend well; a large gap leaves voids that paste must
fill, raising cement demand and shrinkage.

## The site temptation

Adding water to improve workability raises w/c and lowers strength. Every litre per
cubic metre is roughly 0.003 on w/c at 360 kg cement — small per bucket, large over
a slab. A plasticiser is the engineering answer; the hose is the common one.
