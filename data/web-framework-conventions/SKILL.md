---
name: web-framework-conventions
description: Apply web app conventions - validated input, authorized mutations, minimal responses, typed results, consented analytics; framework rules in references/. Use when writing or reviewing Next.js or other web app code.
license: MIT
compatibility: "Claude Code"
paths:
  - "next.config.*"
  - "**/next.config.*"
  - "**/app/**/*.ts"
  - "**/app/**/*.tsx"
  - "**/pages/**/*.ts"
  - "**/pages/**/*.tsx"
  - "**/middleware.ts"
---

# Web framework conventions

- Validate every input from forms, APIs and route parameters with a schema validator (for example Zod with `.safeParse()`, Pydantic, a Django form or serializer) before using it. A path segment is user input too.
- Every endpoint that changes data (a route handler, a view, a form or Server Action) is public, callable without the UI: it validates its arguments, re-checks the session, and checks that the caller may act on the resource it changes (ownership, not only login). A check in the page, the layout or an edge redirect does not cover it.
- Keep data access in one server-side layer that runs the authorization check and returns only the fields the caller needs, never a raw database record; only that layer imports the database client and reads secrets.
- Never put a secret in a variable the framework ships to the browser (`NEXT_PUBLIC_`, `VITE_`, `PUBLIC_`).
- A UI mutation returns `{ ok: true, data? } | { ok: false, error }`, where `error` is the `{ code, message, details? }` object from `developer-os:error-handling-conventions`; an HTTP API answers errors in that skill's envelope.
- Route analytics calls through the project's tracking wrapper when one exists, behind a consent gate where the platform requires consent.

Framework rules and probes: `references/<framework>.md` beside this file (`nextjs`); read the one for the code at hand. For a framework with none, apply the rules above.
