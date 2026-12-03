# Fundamentals

## Trust boundaries

Data is untrusted until it crosses a validated boundary. Browsers can send
anything; internal services can be compromised; a database row can contain an
attack payload from years ago. Validate on entry, encode on output.

## Authentication vs authorisation

- Authentication: who is this?
- Authorisation: may this subject perform this action on this object?

Most real breaches are authorisation failures: the check exists on the route but
not on the object, or only in the UI.

## Injection

The rule is simple: **data never becomes code**.

| Sink | Safe pattern |
|---|---|
| SQL | parameterised query / ORM binding |
| shell | argument arrays, no shell string |
| HTML | contextual escaping |
| template | autoescape on, no user templates |
| deserialisation | safe formats (JSON), never pickle of untrusted data |

## Secrets

A secret in source code is public once pushed. Environment variables are better
but still visible to any process on the host; a secret manager with short-lived
credentials is the target.

## Dependencies

Every dependency runs with your privileges. Pin versions, audit regularly, and
delete unused packages. A transitive dependency is still your attack surface.

## Failure modes

Fail closed. A missing authorisation check must deny, not allow. Error messages
should not confirm existence of objects the caller cannot see.
