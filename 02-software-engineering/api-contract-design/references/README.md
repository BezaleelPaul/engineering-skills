# References

- Google API Design Guide — resource design, standard methods, errors.
- OpenAPI Specification 3.0 — the format this tool lints.
- Stripe API reference — idempotency keys, cursor pagination, error shapes.
- `se.application-security` — authorisation and secret handling for the same
  endpoints.

## Tool limits

`api_lint.py` validates document structure and required sections. It does not
validate JSON Schema semantics, run the service, or detect backwards-incompatible
changes between two specs. Add a contract test and a diff review for those.
