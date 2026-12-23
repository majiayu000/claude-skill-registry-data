---
name: kit-api-contracts
description: Use when designing HTTP API inputs, outputs, status codes or compatibility.
license: MIT
---

# Change an API contract deliberately

## Procedure

1. Identify the framework from dependencies and route wiring: FastAPI, plain
   Django, or Django REST framework (DRF). Do not infer it from an `api/`
   directory. Locate schemas, clients, the published API description, and
   versioning policy; record wire shapes, statuses, headers, and errors.
2. Design resources, methods, and status codes per
   [REST resource design](references/rest-resource-design.md).
3. Validate untrusted input at transport entry; do not pass framework request
   objects inward. Define missing, null, malformed, and out-of-range behavior
   separately.
4. Return only intended fields; never expose internal models, credentials, or
   personal data. For FastAPI, use its
   [response-model rules](references/openapi-contract-testing.md) without
   repeating an identical return annotation in `response_model=`.
   Plain Django requires explicit serialization; DRF uses serializers.
   Neither turns a view's return annotation into a response schema; follow
   the companion skill kit-django-service, reference
   `references/api-and-drf.md`.
5. Implement the API's [problem details](references/problem-details.md)
   contract (`application/problem+json`) for application-generated errors,
   mapping domain failures without stack traces or provider details.
   Framework default errors are not this contract; test method,
   authentication, validation, and CSRF failures too. Middleware, proxy, and
   server responses may bypass application handlers; see the companion skill
   kit-fastapi-service, reference `references/middleware.md`.
   Record their actual behavior rather than assuming templates normalize it.
6. Bound growing collections with a documented pagination strategy; use
   [cursor pagination](references/pagination.md) where appropriate or the
   project's native DRF pagination with its wire shape recorded.
7. Make retries safe: use idempotent methods or an `Idempotency-Key` per
   [idempotency](references/idempotency.md); document non-idempotent effects.
8. Select the schema owner: FastAPI generation, an explicitly chosen DRF
   generator, or a maintained schema for plain Django. Record the OpenAPI
   version and validate against that version. The supplied
   [template](assets/openapi.yml.template) and
   [contract-testing reference](references/openapi-contract-testing.md)
   target 3.1; do not relabel a 3.0 generator's output as 3.1. Lint the
   description with Redocly CLI and a committed `redocly.yaml` from
   [redocly.yaml.template](assets/redocly.yaml.template), or with the
   project's existing linter; run a pinned CLI as shown under Assets.
9. Classify every difference from the released description with
   [compatibility rules](references/compatibility-rules.md), using
   [compare_openapi.py](assets/compare_openapi.py) or the project's diff tool,
   and record decisions in the [contract review](assets/contract-review.md.template).
10. For unavoidable breaking changes, version and deprecate per
    [versioning and deprecation](references/versioning-deprecation.md)
    (`Deprecation`, `Sunset`, and `Link` headers, published timeline).
11. Test successful serialization and representative invalid, unauthorized,
    not-found, conflict, and idempotent-retry cases
    (adapt the FastAPI-specific
    [test template](assets/test_router_contract.py.template), or use
    the companion skill kit-django-service, reference `references/testing.md`).
    Probe host rejection, allowed and rejected CORS preflight, and unhandled
    500 responses in the actual serving stack, with server-exception
    propagation disabled when using a test client. Verify status, media type,
    body, and required headers before promising end-to-end uniformity.
12. Update examples, changelog, and migration notes when clients must change.

## Acceptance gates

- The published description validates at its declared OpenAPI version and every operation has an
  `operationId`, documented success and error responses, and schemas; the
  configured linter (`redocly lint`) reports no errors.
- The compatibility diff shows no unapproved breaking change; approved ones
  have a version or deprecation plan and named consumers.
- Application-generated 4xx and 5xx responses use the shared problem schema
  ([JSON Schema](assets/problem-details.schema.json.template)).
  Middleware/server responses have separately verified contracts or explicit
  limitations; a uniform-contract claim requires fixing any observed gaps
  at their owning boundary, not merely copying a template.
- Provider contract tests assert status, media type, headers, and schema
  validity for success and each documented error.
- No FastAPI route passes a `response_model` identical to its return annotation
  ([check_response_model_redundancy.py](assets/check_response_model_redundancy.py)).

## Failure modes

Removed paths or methods, new required fields, removed enum values, changed
units, altered pagination, inconsistent error envelopes, leaked error details,
and non-idempotent retries that duplicate effects.

## Recovery

Follow the published versioning and rollback policy. Keep a compatibility
adapter only while a real old consumer needs it, with a test and a removal date.

## Assets

| Asset | Purpose |
| --- | --- |
| [openapi.yml.template](assets/openapi.yml.template) | OpenAPI 3.1 contract with pagination, idempotency, and problem responses |
| [redocly.yaml.template](assets/redocly.yaml.template) | Redocly CLI lint configuration extending `recommended` |
| [problem-details.schema.json.template](assets/problem-details.schema.json.template) | RFC 9457 envelope as JSON Schema 2020-12 |
| [router.py.template](assets/router.py.template) | FastAPI router with explicit models and problem handlers |
| [test_router_contract.py.template](assets/test_router_contract.py.template) | FastAPI provider tests against the published schema |
| [contract-review.md.template](assets/contract-review.md.template) | Compatibility evidence record |
| [compare_openapi.py](assets/compare_openapi.py) | Standard-library breaking-change report for JSON descriptions |
| [check_response_model_redundancy.py](assets/check_response_model_redundancy.py) | FastAPI-only: flags `response_model` equal to the return annotation |

From this skill directory, with project-supplied JSON schema snapshots and
source paths (the second command applies only to FastAPI):

```text
python assets/compare_openapi.py released.json candidate.json
python assets/check_response_model_redundancy.py src --require-type
```

Both print one finding per line and exit 1 on findings. A path-only text diff
cannot certify compatibility; neither can these scripts alone.

Run Redocly from the directory holding `redocly.yaml`; it exits non-zero on
errors. Use an exact `@redocly/cli` version from the project's locked Node
tooling (`bun run redocly lint`) or, without Node tooling, the published image
pinned by tag and digest:

```text
docker run --rm -v "$PWD:/spec" redocly/cli:<version>@sha256:<digest> lint
```

Never run an unpinned `npx` or `bunx @redocly/cli@latest`.

## References

- [API contract guide](references/guide.md): gates, verification, recovery.
- [REST resource design](references/rest-resource-design.md)
- [Problem details](references/problem-details.md)
- [Pagination](references/pagination.md)
- [Idempotency keys](references/idempotency.md)
- [Versioning and deprecation](references/versioning-deprecation.md)
- [OpenAPI 3.1 contract testing](references/openapi-contract-testing.md)
- [Backwards-compatibility rules](references/compatibility-rules.md)

Do not call an endpoint backward-compatible based only on its internal Python type.
