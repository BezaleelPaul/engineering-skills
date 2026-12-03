# Fundamentals

## Failure conditions and DAL

| Effect | DAL | Software objectives |
|---|---|---|
| catastrophic | A | most rigorous, independence |
| hazardous | B | rigorous |
| major | C | substantial |
| minor | D | basic |
| no effect | E | none |

The effect is on the aircraft and occupants, not on the box. A function can be
DAL A while its display is DAL C; the allocation is per function.

## Buses

- **ARINC 429**: point-to-point, slow, simple, ubiquitous in legacy systems.
- **AFDX**: switched Ethernet with virtual links and bounded latency.
- **CAN**: robust, lower rate, used in some subsystems.
- **Time-triggered**: deterministic schedules (TTP, TTEthernet).

Bandwidth is shared; the worst-case message rate sets the design.

## Partitioning

ARINC 653 time and space partitioning lets functions of different DALs share a
module. The partition must be enforced by the RTOS and the MMU, and verified.

## Redundancy

Duplex, triplex or dissimilar redundancy. Common cause — power, sensors, software,
maintenance — is the failure mode the analysis must address.

## Timing

Worst-case execution time plus interference, not average load. A task set that meets
its deadline on average can miss under the worst-case phasing.

## Evidence

Requirements traceability, test coverage, reviews, configuration management. The
certification authority accepts evidence, not intent.

## Change control

A change to a DAL A item re-opens the evidence. The process is part of the product.
