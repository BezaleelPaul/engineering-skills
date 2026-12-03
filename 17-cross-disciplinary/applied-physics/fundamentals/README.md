# Fundamentals

## Seven base dimensions

| Dimension | SI unit |
|---|---|
| mass | kg |
| length | m |
| time | s |
| electric current | A |
| temperature | K |
| amount | mol |
| luminous intensity | cd |

Everything else is a product of powers of these. A dimension is a 7-tuple of
exponents; the tool stores it that way.

## Derived quantities worth memorising

| Quantity | Unit | In base units |
|---|---|---|
| force | N | kg·m·s⁻² |
| energy | J | kg·m²·s⁻² |
| power | W | kg·m²·s⁻³ |
| pressure | Pa | kg·m⁻¹·s⁻² |
| charge | C | A·s |
| voltage | V | kg·m²·s⁻³·A⁻¹ |
| resistance | Ω | kg·m²·s⁻³·A⁻² |
| capacitance | F | kg⁻¹·m⁻²·s⁴·A² |
| inductance | H | kg·m²·s⁻²·A⁻² |
| magnetic flux | Wb | kg·m²·s⁻²·A⁻¹ |
| flux density | T | kg·s⁻²·A⁻¹ |

## The three checks

1. **Homogeneity:** both sides of an equation have the same dimension.
2. **Magnitude:** the answer is within ~3× of a one-significant-figure estimate.
3. **Boundary:** the unit at the interface (datasheet, connector, ADC) matches
   the unit in the calculation.

## Energy vs power

`1 W × 1 h = 3600 J`, but `1 kW·h = 3.6 MJ`. Power is a rate; energy is the
integral. Most factor-3600 errors are this distinction.
