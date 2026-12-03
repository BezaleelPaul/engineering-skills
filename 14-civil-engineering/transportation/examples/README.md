# Example: the wet-road distance

```sh
python3 tools/transport.py ssd --speed 100 --friction 0.35
# SSD 181.8 m  (reaction 69.4 + braking 112.4)
```

At 100 km/h with a 2.5 s reaction and wet friction 0.35, the driver needs 182 m to
stop: 69 m of travel before the brakes bite, and 112 m of braking. Every crest curve
and every obstruction must leave that line of sight.

## The grade

```sh
python3 tools/transport.py ssd --speed 100 --friction 0.35 --grade -0.05
# SSD 199.1 m
```

A 5% downgrade adds about 17 m. On a mountain road, the design speed and the SSD
must be consistent with the descent, not the flat approach.

## Dry versus wet

Using `f = 0.7` gives about 146 m — a 20% shorter, cheaper curve that fails in rain.
The standard uses a wet friction value for exactly this reason.
