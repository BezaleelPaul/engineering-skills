# Procedure: evaluate a process choice

1. State the feature size and the layer that needs it.
2. Compute resolution and DOF for the available optics.
3. Check the process window: focus, overlay, etch bias.
4. Count masks and estimate cost per layer.
5. Compute gross dies per wafer and subtract edge loss.
6. Apply the yield model to get good die.
7. Compare nodes on cost per good die, not resolution alone.
8. Record the node, assumptions and measurements.

**Acceptance:** resolution and DOF computed, die count and yield referenced.

**Stop:** the feature is below the resolution at a usable DOF.

**Rollback:** keep the previous process split until qualified.
