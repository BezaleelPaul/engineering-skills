# Procedure: plan for EMC

1. State the standard, the limit, the distance and the detector.
2. List the noise sources: switching frequency, clocks, edges, cables.
3. Compute the harmonic frequencies that could fail.
4. Choose a filter and check its attenuation at those frequencies.
5. Place the filter at the source with a short return path.
6. Design for ≥6 dB margin, not 0 dB.
7. Review the layout: high-di/dt loops, return paths, cable exits.
8. Pre-scan early; fix the largest offender; repeat.
9. Keep the test report with the build configuration.

**Acceptance:** limit and distance stated, attenuation sufficient, margin ≥6 dB.

**Stop:** the filter needed is too large or costly.

**Rollback:** keep the last compliant build.
