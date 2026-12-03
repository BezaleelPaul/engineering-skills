# Fundamentals

## Resources and identity

A resource is a noun with a stable identity: `/orders/{id}`. Collections are
plural, operations are HTTP methods. RPC-style endpoints (`POST /orders/{id}:cancel`)
are acceptable for actions that are not CRUD.

## Status codes worth memorising

| Code | Meaning | Common misuse |
|---|---|---|
| 200 | OK | returning 200 with `{error}` in the body |
| 201 | Created | missing `Location` |
| 204 | No content | 200 with empty body |
| 400 | Client error | using it for server bugs |
| 401 vs 403 | unauthenticated vs forbidden | conflating them |
| 404 | Not found | hiding authorisation failures |
| 409 | Conflict | retryable state races |
| 429 | Rate limited | missing `Retry-After` |
| 5xx | Server fault | leaking stack traces |

## Error envelope

One shape everywhere:

```json
{"error": {"code": "ORDER_NOT_FOUND", "message": "No order with that id",
           "request_id": "..."}}
```

Codes are stable strings; messages are for humans; request ids make support
possible.

## Pagination

- **Cursor** for large or changing collections: stable under inserts.
- **Limit/offset** only for small, stable sets; it skips and duplicates rows
  under concurrent writes.

## Idempotency

A retried write must not duplicate. `Idempotency-Key` maps a client key to the
first result; the server replays it. Without this, network retries create double
orders and double charges.

## Versioning

Prefer additive change: new optional fields, new endpoints. Use a version
segment or media type only for breaking changes, and support the old version for
a published deprecation window.
