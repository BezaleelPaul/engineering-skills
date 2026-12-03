# Example: strength and settlement

```sh
python3 tools/geo.py bearing --c 10 --phi 30 --gamma 18 --b 1.5 --df 1
# qu 935 kPa  qa 312 kPa  (Nc 30.1, Nq 18.4)
```

A 1.5 m strip footing at 1 m depth: 935 kPa ultimate, 312 kPa allowable at a factor
of 3. The capacity is not the design; the settlement at the working load may govern.

## The water table

Raise the water table to the footing base and the effective unit weight halves. The
self-weight term falls, and the construction case may need dewatering and uplift
checks. A bearing number computed above the water table is optimistic for a site
where the water rises.

## What the formula assumes

A strip footing, general shear failure, homogeneous soil and no adjacent loads.
Real footings are rectangular, near other footings and on layered ground; the shape
and depth factors and a settlement analysis are part of the design.
