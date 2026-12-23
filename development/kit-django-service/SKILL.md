---
name: kit-django-service
description: Use when building Django services, settings, health or migrations.
license: MIT
---

# Build and wire a production Django service

## Procedure

1. Read `manage.py`, the settings, URLs, middleware, apps, and tests. Confirm
   Django fits per the [guide](references/guide.md); target Django 5.2 LTS
   (`django>=5.2.20,<5.3`) on Python 3.13 and move to the next LTS when it
   ships. Place modules per the [service layout](references/service-layout.md);
   keep feature apps, models, and querysets native. Extract plain modules for
   genuinely framework-independent policy, not mandatory service/repository
   wrappers around routine ORM operations (`kit-hexagonal-architecture`).
2. Validate `APP_*` variables once in [environment.py](assets/environment.py.template):
   a required `APP_ENVIRONMENT` stage (`local`, `dev`, `test`, `staging`,
   `prod`; no default), `APP_ALLOWED_HOSTS` as a JSON list, and
   `APP_POSTGRES_*`. Map them to Django only in
   [settings.py](assets/settings.py.template); nothing else reads
   `os.environ` (writes such as `DJANGO_SETTINGS_MODULE` are fine). Follow
   [settings and security](references/settings-and-security.md): `DEBUG`
   only in `local`, `ALLOWED_HOSTS` exactly as configured (no localhost or
   `testserver` in deployed stages), proxy SSL header, HTTPS redirect, HSTS,
   and secure cookies outside `local`.
3. Register project checks in [apps.py](assets/apps.py.template)
   (`ServiceConfig`); a signing app without `APP_SECRET_KEY`
   (`SECRET_KEY_CONFIGURED` false) fails `app.E001`.
4. Serve JSON with plain views and `JsonResponse`
   ([views](assets/views.py.template), [URLs](assets/urls.py.template)):
   parse, authorize, perform the operation, and serialize the result explicitly.
   Raise [`ServiceError`](assets/exceptions.py.template) subclasses; the one
   `PROBLEMS` mapping in [errors.py](assets/errors.py.template) (MRO lookup,
   `ServiceErrorMiddleware` last) turns them into RFC 9457 problems through
   [problem_response](assets/problems.py.template), which adds a `urn:uuid`
   `instance`, `Cache-Control: no-store` and one `app.problems` record. Point
   `handler400/403/404/500` and `CSRF_FAILURE_VIEW` at `app.errors`. Keep `CsrfViewMiddleware`: only views that verify bearer
   headers and never accept cookie/session authentication may add `csrf_exempt`.
   Add DRF or Django Ninja only when serializers or generated OpenAPI justify
   it; see [API and DRF](references/api-and-drf.md).
   `kit-api-contracts` owns wire compatibility.
5. List the [request-context middleware](assets/middleware.py.template)
   first and the [health middleware](assets/health.py.template) second in
   `MIDDLEWARE`. The first keeps a safe inbound `X-Request-ID` or issues a
   UUID4, echoes it, adds the API `Content-Security-Policy` and
   `Cache-Control: no-store` unless a view set them, and writes one
   `app.access` record. The second answers
   liveness without dependencies and readiness with a bounded `SELECT 1`
   (503 on failure) before host validation and the HTTPS redirect
   ([operations](references/operations.md)).
6. Configure PostgreSQL with the built-in backend, psycopg 3,
   `CONN_MAX_AGE`, `CONN_HEALTH_CHECKS`, and timeouts. For managed identity
   (`APP_POSTGRES_ENTRA_AUTHENTICATION`), use the
   [Entra backend](assets/entra_postgresql_backend.py.template) as
   `app.postgresql` with `MANAGED_IDENTITY_CLIENT_ID` in the database
   settings and no psycopg pool; token failures surface as `OperationalError`
   so readiness returns 503
   ([database and migrations](references/database-and-migrations.md)).
7. Run `makemigrations --check --dry-run` in CI and apply migrations in a
   release job, never at web start-up; phase risky changes with
   `kit-database-migrations`.
8. Serve with gunicorn `gthread` from [wsgi.py](assets/wsgi.py.template),
   which exports traces only, once, through `ManagedIdentityCredential`
   when the typed environment provides a connection string, excludes health
   paths, and scrubs raw URL attributes. Choose ASGI only when views are
   async end to end; never block inside `async def`.
9. Log JSON lines to stdout through `LOGGING` with the
   [request filter and formatter](assets/logging.py.template): `timestamp`
   first, then `request_id` and `trace_id` bound by the middleware only, and
   per-event fields from `EVENT_FIELDS`; every string passes
   `mask_personal_data`, which masks CPR numbers. Never log
   headers, bodies, query strings, or tokens. Enforce rate limits at the edge
   (Front Door WAF or API Management), not in workers; see
   [settings and security](references/settings-and-security.md) for CORS,
   cookies, and request size.
10. Test with pytest-django ([test template](assets/test_health.py.template),
    [testing](references/testing.md)): health live/ready/503, JSON 404 and
    CSRF 403, redirects, query budgets, `check --deploy`, and migrations.
    Enable Ruff `DJ`.
11. Run [check_django_settings.py](assets/check_django_settings.py) on the
    source, then the project gate.

```text
python check_django_settings.py src
python check_django_settings.py src --rule raw-sql-format --exclude migrations
python check_django_settings.py --self-test
python manage.py check --deploy --fail-level WARNING
python manage.py makemigrations --check --dry-run
```

The checker prints `path:line: [rule] message` and exits 0 clean, 1 with
findings, 2 on usage or input errors. It parses source only; it does not
prove runtime settings.

## Acceptance gates

- Only `environment.py` and `settings.py` read configuration; the checker
  reports no findings (environment writes are allowed).
- `check --deploy --fail-level WARNING` passes with production-shaped
  synthetic values; every silenced check has a written reason.
- Request context then health lead `MIDDLEWARE`; liveness has no dependency
  calls and readiness returns 503 within the probe timeout when the database
  fails. Every response carries `X-Request-ID`.
- Every error response, including CSRF rejections, is JSON problem details;
  5xx bodies are generic.
- `makemigrations --check` is clean and migrations run as a release step.
- Logs and traces carry no headers, bodies, query strings, raw URLs, tokens,
  or unmasked CPR numbers.
