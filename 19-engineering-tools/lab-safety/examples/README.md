# Example: a 48 V bench assessment

```json
{
  "activity": "Bench test of a 48 V supply",
  "assessor": "A. Engineer",
  "ppe": ["safety glasses", "insulated gloves"],
  "isolation": "lock-out/tag-out on mains feed",
  "emergency": "E-stop and first-aid kit; call 112",
  "hazards": [
    {"name": "electric shock", "likelihood": 2, "severity": 4,
     "controls": ["one-hand rule", "insulated tools"]},
    {"name": "capacitor discharge", "likelihood": 2, "severity": 3,
     "controls": ["bleeder resistor", "verify dead"]}
  ]
}
```

```sh
python3 tools/risk_assessment.py audit assessment.json
# 'Bench test of a 48 V supply': 2 hazard(s), max score 8
#   8  electric shock (L2xS4, 2 controls)
#   6  capacitor discharge (L2xS3, 2 controls)
# exit 0
```

## When it blocks

Raise shock likelihood to 4: score 16, the audit reports a blocker and exits 1.
The activity must be redesigned (lower voltage, interlock, remote operation) or
rejected — not justified in a sentence.
