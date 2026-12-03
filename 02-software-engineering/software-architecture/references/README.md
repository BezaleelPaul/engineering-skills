# References

- Richards & Ford, *Fundamentals of Software Architecture* — coupling,
  architecture characteristics, trade-off analysis.
- Ousterhout, *A Philosophy of Software Design* — deep modules, information
  hiding, complexity as change cost.
- Nygard, *Documenting Architecture Decisions* — the ADR format used here.
- Python `ast` documentation — the parser behind `deps.py`.

## Limits of static analysis

The tool resolves imports inside one tree. It does not follow installed
packages, dynamic imports, or runtime wiring. Report the graph as "static import
structure", never as "the architecture".
