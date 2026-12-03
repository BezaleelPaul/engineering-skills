# Procedure: risk assessment

1. Describe the activity and the people involved.
2. List hazards by energy type.
3. Score likelihood and severity (worst credible case).
4. Apply the hierarchy; document controls for scores ≥ 8.
5. Define isolation for every stored-energy source.
6. Write the emergency plan and briefing.
7. Audit with `tools/risk_assessment.py`.
8. Walk the bench; re-audit after any change.

**Acceptance:** no errors, scores ≥ 8 controlled, max ≤ 12, isolation/emergency
stated.

**Stop:** residual score > 12 or uncontrolled high risk.

**Rollback:** the assessment is versioned with the setup.
