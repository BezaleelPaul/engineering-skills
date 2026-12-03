# Fundamentals

## The SLAM problem

Estimate the robot trajectory and the map at the same time, from noisy
measurements. Neither is known, which is why it is harder than tracking.

## Front end / back end

- **Front end**: scan matching, feature association, pose tracking.
- **Back end**: graph optimisation, loop closure, map fusion.

A front-end failure loses tracking; a back-end failure drifts slowly.

## Loop closure

Recognising a previously visited place and adding a constraint. Without it, error
accumulates without bound; with a wrong one, the map folds.

## Metrics

- **ATE**: absolute trajectory error, global alignment.
- **RPE**: relative pose error, local drift.

Report both, on aligned frames, over multiple sequences.

## Failure modes

Feature-poor corridors, motion blur, dynamic crowds, scale ambiguity in
monocular systems, and map staleness in changing environments.
