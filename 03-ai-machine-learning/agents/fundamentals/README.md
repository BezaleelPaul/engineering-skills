# Fundamentals

## The loop

```
observe → decide → act (tool) → observe → ... → done | failed
```

The model proposes; the harness executes and validates. Keeping that split explicit
is what makes permissions and budgets enforceable.

## Tool contract

Each tool needs:

- a precise name and description (the model chooses by description)
- a schema for arguments, with units
- declared side effects and required permission
- a bounded output size

A vague description is a wrong-tool bug waiting to happen.

## Stopping conditions

- `done` from the model, with an answer and evidence
- a hard step, time or cost budget
- a repeated-state detector (loop)
- a tool error that cannot be recovered

Without an explicit stop, the default is an unbounded loop.

## Trajectory metrics

| Metric | Meaning |
|---|---|
| exact match | same steps in the same order |
| precision | share of taken steps that were expected |
| recall | share of expected steps that were taken |
| F1 | harmonic mean |
| loops | consecutive repeats |
| budget | steps versus the allowed maximum |

A correct answer with a duplicated call and a loop is not a clean run. Scoring the
trajectory catches cost and reliability problems that a final-answer check hides.

## Permissions

Enforce at the boundary: the harness refuses a tool the agent is not allowed to
call, regardless of what the prompt says. Prompt-level instructions are not a
security control.

## Untrusted tool output

A web page or a file can contain text that looks like an instruction. The harness
must keep tool output labelled as data, and any action with side effects needs
approval or validation.

## Failure taxonomy

- **loop**: the same call repeats
- **omission**: a required step is skipped
- **commission**: an unexpected or destructive step
- **premature answer**: done before the evidence
- **budget exhaustion**: no structured failure

Name the failure before changing the prompt; each has a different fix.
