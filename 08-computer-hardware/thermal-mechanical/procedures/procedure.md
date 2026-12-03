# Procedure: size a thermal path

1. Find the junction limit and the worst-case power and ambient.
2. Draw the resistance network: junction, case, interface, sink, ambient.
3. Compute Tj; compare with the limit.
4. If over, compute the required sink resistance.
5. Check the airflow the enclosure can deliver at that resistance.
6. Choose the TIM and mounting force for the assumed `Rcs`.
7. Check thermal cycling and CTE mismatch.
8. Measure at worst case, then add margin.
9. Record the assumptions and the measurement.

**Acceptance:** Tj computed, sink budget met, airflow and TIM justified, measured.

**Stop:** the required sink does not fit or the airflow cannot support it.

**Rollback:** keep the previous design until measured.
