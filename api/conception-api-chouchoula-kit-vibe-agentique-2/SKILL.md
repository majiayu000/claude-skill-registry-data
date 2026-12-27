---
name: conception-api
description: Design a clear, durable REST or GraphQL API - resources, verbs, HTTP codes, standard errors, pagination, filters, versioning, idempotency, OpenAPI contract. Use before creating or changing public endpoints or endpoints shared between teams.
---

# API design

## Goal
A predictable, documented API that can evolve without breaking its consumers.

## REST: conventions
| Action | Method | Path | Success |
|---|---|---|---|
| List | GET | `/orders?status=paid&limit=20&cursor=…` | 200 |
| Read | GET | `/orders/{id}` | 200 |
| Create | POST | `/orders` | 201 + `Location` |
| Replace / update | PUT / PATCH | `/orders/{id}` | 200 |
| Delete | DELETE | `/orders/{id}` | 204 |
| Business action | POST | `/orders/{id}/cancel` | 200 or 202 |

- Plural, lowercase resources, opaque identifiers (UUID) rather than exposed sequential ones.
- Error codes: 400 invalid input, 401 not authenticated, 403 forbidden, 404 not found (also to avoid revealing that someone else's resource exists), 409 conflict, 422 business rule, 429 too many requests, 5xx server error.

## Standard errors (RFC 9457 "Problem Details")
```json
{ "type": "https://api.example/errors/validation", "title": "Invalid data",
  "status": 400, "detail": "The quantity field must be positive",
  "errors": [{ "field": "quantity", "message": "must be > 0" }] }
```
Never a stack trace, SQL query or server path in the response.

## Lists
Mandatory pagination (cursor for large volumes, capped `limit`), sorting and filters on an allow-list of fields, response with `next_cursor`.

## Evolution
- Compatible additions: new optional fields, new endpoints.
- Breaking changes: new version (`/v2` or a header), announced deprecation period (`Deprecation`, `Sunset`).
- Never change the meaning of an existing field.

## Reliability
- Idempotency of sensitive creations (payment, order) through the `Idempotency-Key` header.
- Timeouts, body size limits, documented rate limiting (`RateLimit-*`).

## Contract
Describe the API in OpenAPI 3.1 (or a GraphQL schema) in the repository, generate types and clients if possible, test the contract in CI.

## GraphQL: points of attention
Limit depth and complexity, disable introspection in production if the API is not public, authorisation in the resolvers (not only on the root query), avoid N+1 (DataLoader).

## Security
See the `api-authentication-authorization` skill: authentication, object-level access control, mass assignment, CORS.
