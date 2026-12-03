# Fundamentals

## Risk assessment order (ISO 12100)

1. Eliminate the hazard by design.
2. Guard or isolate what remains.
3. Warn and train for what is left.
4. Provide protective equipment as the last resort.

A safety function addresses the residual risk; it is not a substitute for
designing the hazard out.

## Performance level

PL `a`..`e` describes the reliability of a safety function. It is derived from
the architecture (Category), component reliability (MTTFd) and diagnostic
coverage (DCavg).

## Risk graph (ISO 13849-1)

| Severity | Frequency | Avoidance | Required PL |
|---|---|---|---|
| S1 slight | F1 seldom | — | a |
| S1 slight | F2 frequent | — | b |
| S2 serious | F1 seldom | — | c |
| S2 serious | F2 frequent | P1 possible | d |
| S2 serious | F2 frequent | P2 not possible | e |

## Categories

| Category | Structure |
|---|---|
| B | single channel, no diagnostics |
| 1 | single channel, well-tried components |
| 2 | single channel plus periodic test |
| 3 | redundant, single fault detected |
| 4 | redundant, single fault detected and accumulated |

## MTTFd bands

Low 3–10 years, medium 10–30, high 30–100. Above 100 the graph caps; use the
standard's method.

## DCavg

Diagnostic coverage: none, low (<60%), medium (60–90%), high (90–99%). Monitoring
is what turns redundancy into reliability.

## Common cause

Redundant channels sharing a power supply, connector or software are not
independent. Diversity and separate routing address it.
