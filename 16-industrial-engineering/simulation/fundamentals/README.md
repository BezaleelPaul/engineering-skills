# Fundamentals

## Discrete-event simulation

The system state changes at events. A clock advances from event to event; there is
no fixed time step. Entities (customers, parts) flow through resources (servers,
machines) and queue when a resource is busy.

## Randomness

Inputs are drawn from distributions. In Python, `random.Random(seed)` gives a
reproducible stream. The seed is part of the experiment record.

## Validation

Before trusting a model, reproduce a case with a known answer — a closed-form
queue, a hand calculation, a historical run. A model that fails validation will
produce confident numbers about the wrong system.

## Warm-up

Starting from an empty system biases early observations. Discard a warm-up period,
or start from a representative state. The choice depends on the measure: transient
behaviour may be the question.

## Replications and intervals

One run is one sample. Run several seeds, compute the mean and a confidence
interval. Report the interval; a difference smaller than the noise is not a result.

## Common random numbers

Compare scenarios with the same seeds, so the random inputs are shared and the
difference is due to the change. This reduces variance without more runs.

## Variance reduction

Antithetic variates, control variates and stratification reduce the number of runs
needed. They are optional; validation and intervals are not.

## Model scope

Every detail costs runtime and adds assumptions. Keep the model as simple as the
question allows, and document what is excluded.

## Output analysis

- **Terminating** simulations end at a natural point; report the distribution.
- **Steady-state** simulations run long; report the interval and the run length.
