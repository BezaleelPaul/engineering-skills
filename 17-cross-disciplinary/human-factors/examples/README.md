# Example: ranking five steps

```sh
python3 tools/usability.py task --step 0.01 --step 0.02 --step 0.005
# success 0.9653  (34.7 failures per 1000)
# weakest step 2 at 0.020
```

Improving step 2 to 0.005:

```sh
python3 tools/usability.py compare --a 0.01,0.02,0.005 --b 0.01,0.005,0.005
# A 0.9653  B 0.9802  improvement +0.0149
```

The change cuts failures from ~35 to ~20 per 1000. Improving the smallest step
instead would be invisible. Ranking is the model's contribution; the absolute
numbers need real observation.

## Beyond the arithmetic

A confirmation dialog on every step would improve the numbers and ruin the task.
The design question is which step deserves friction, and what happens after an
error — not how to add more prompts.
