---
name: house-architecture
description: "House architecture rules across all languages. Use when designing features, services, or CLIs, choosing module boundaries, error handling, domain types, or tenant isolation, or reviewing structure. Covers vertical slices, functional core, DDD, and versioning."
metadata:
  author: "Komputa"
  version: "0.1"
---

# House architecture

These rules hold in every language. The house language skills (`house-dotnet`,
`house-python`, `house-typescript`, `house-shell`) give the mechanics;
`house-otel` holds service patterns (retries, deadlines, the outbox, background
work and the durability ladder). For Rust (until a dedicated skill is warranted),
default to `thiserror` for library/domain errors, `anyhow` at CLI/app edges,
`tokio` for async, and `cargo deny` + `clippy -D warnings` in the gate.

## Precedence

- Where any other installed skill says otherwise, this skill wins.
- A repo's agent instructions file (`AGENTS.md` or `CLAUDE.md`) or an ADR wins
  over this skill for that repo.
- A rule here beats older code in the repo that breaks it. Do not copy a
  pattern a rule forbids, and do not clean up unrelated legacy code inside an
  on-task change.
- Each rule is complete on its own and works under any agent framework, or none.

## Project profile

Read the profile declared in the repo's agent instructions file before the first
design decision; never infer it from the code. A **tenant** is one separate set
of data; a **user** is one person who signs in (several users may share one
tenant).

| Field | Values | What it decides |
|---|---|---|
| Tenants now | one, many | Whether row-level security and an isolation test per slice apply now |
| Tenants later | one, many | Whether the shape for isolation is built now |
| Users now | one, many | Whether sign-in and the verified actor apply now |
| Users later | one, many | Whether the design leaves room for sign-in, roles and the actor on each audit row |

- **Tenants later is many**: build the isolation shape now (owned rows carry
  their tenant from a verified identity through one global filter); RLS and
  per-slice isolation tests wait until tenants now is many.
- **Users many, tenants one**: users share data, so no per-user isolation
  filter; plan for sign-in, roles and the actor in every audit row.
- **No profile**: propose a value for each field once before the first design
  decision.

## The rules in one screen

Read the linked reference before applying a rule in depth.

**Structure** ([references/structure.md](references/structure.md))
- Apps and services use vertical slices: one folder per use case whose handler
  uses data access directly (no service or repository layer on top). Libraries
  and CLIs use a few deep modules instead.
- Single-host apps start with vertical slice folders (`Features/`, `Domain/`,
  `Infrastructure/`) inside 1–2 projects; split into separate projects/packages
  only when a second host, independent deployment, or compiler-enforced boundary
  seam demands it.
- Keep use-case handlers host-neutral (never pass `HttpContext`, UI state, or
  CLI handles). Each host is a thin adapter that calls the handlers; remote
  clients go through the API host using one of two sanctioned multi-device
  shapes (shared native Desktop + Mobile, or Desktop + Web/WASM/PWA
  mobile/tablet) over shared contracts or OpenAPI ([references/structure.md](references/structure.md)).
- Data shape and scaffold come first: core domain types, read paths, build, lint
  and test setup land before features.
- Domain rules live in their slice and move to a pure, I/O-free shared core when
  a second slice needs them.
- Commands and queries are separate slices; queries project instead of loading
  entities to map them. At most three layers (adapter, handler, data access); a
  fourth needs an ADR.
- One deployable (modular monolith) by default; a second service needs a named
  reason in an ADR. Slices meet only through a public module, held by an
  architecture test from the second feature area.
- No interface with one implementation (a test fake counts as a second). Shape
  code for parallel change so new features add files rather than growing a
  shared one.
- Non-product helper scripts live in top-level `tools/`, outside the product
  build but still covered by the repo's lint and secret scans.
- Backend-to-frontend live updates default to **Server-Sent Events** (`text/event-stream`)
  for server-to-client push and **SignalR** (`.NET`) or **WebSockets** (non-`.NET`) for
  bidirectional interactive sessions. Avoid long polling and ban unconditional client
  polling (`refetchInterval` / `setInterval` / `hx-trigger="every Ns"`) against backends
  we own; narrow exceptions require a comment or ADR.

**Domain and style** ([references/domain.md](references/domain.md))
- Functional core, imperative shell: decisions and calculations are pure and
  immutable by default. Use a state machine only where real states exist.
- Parse at the edge into domain types; avoid primitive obsession. Money is whole
  minor units or exact decimal, never float.
- Entities with rules have private state and return results; simple CRUD tables
  need no domain ceremony. Aggregates exist only at real consistency boundaries.
- Tenant isolation uses one global data-access filter from a verified identity,
  backed by Postgres row-level security on shared tables. Messages carry the
  verified tenant; consumers refuse messages without one.
- One anti-corruption layer per external API; the domain never sees wire types.
- Code uses `CONTEXT.md` glossary terms. Write an ADR only for architecturally
  significant, hard-to-reverse decisions (storage/format shifts, public
  contracts, module/service boundaries, foundational dependencies)—not routine
  additive migrations or minor utility packages.

**Errors** ([references/errors.md](references/errors.md))
- Prefer: (1) define errors out of existence, (2) return a typed result with a
  kind for expected failures, (3) throw exceptions only for bugs or
  infrastructure faults. Never use exceptions for control flow.
- At **use-case handler boundaries**, expected failures are results with a kind
  and not found is a failure kind—never `null`, `None`, or `undefined`. Internal
  helper lookups and genuinely optional fields may still use nullable/optional
  types.
- Validate once at the boundary; trust inside. Catch exceptions in one place per
  host. Never swallow an error without a comment explaining why.

**Tests** ([references/tests.md](references/tests.md))
- Write a test only when you can name the defect it catches. Most tests drive a
  slice from outside against real infrastructure; use fast unit and
  property-based tests for the pure core and parsers.
- Test each behaviour once, at the highest seam where it is cheap. Cover
  untrusted/stranger-facing parsers with a concise bad-input table test and
  High-risk boundaries with one test per High risk.
- Keep test volume proportionate to risk and complexity (no rigid 1:1 cap). For
  product-logic bug fixes, prove the regression test fails before the fix and
  passes after, then commit the test and fix together so every commit stays
  green for `git bisect`.
- Use hand-written fakes only for third-party APIs, clock and randomness (no
  mocking libraries). Fake your own port above an adapter; test adapters against
  real servers in containers.

**Change** ([references/change.md](references/change.md))
- Keep diffs on task; subtract before adding; fix every occurrence of the same
  bug in one change, and file unrelated clean-up separately.
- Aim at the end state: inside the repo, migrate all callers and delete the old
  path in one change without shims. External contracts and stored data follow
  expand, migrate, contract.
- Deploying is not releasing: gate unfinished or risky user-facing changes
  behind a flag whose removal is tracked. Measure before optimising and state
  before/after numbers.
- One semver source of truth per project, tagged per release and exposed at run
  time. Comments explain only traps, dated measurements, reversals or upstream
  constraints (no tracker IDs).
- Dependencies use ranges up to the next major, a committed lock file refreshed
  weekly, and a seven-day cooldown (security fixes skip the wait in their own
  PR).

## When you review

Check the change against the rules above, plus:
- **Deletion test:** if deleting a new abstraction simplifies the code with no
  loss, it is shallow—remove it.
- **Layer count:** more than three layers between entry point and data access is
  a finding unless backed by an ADR.
- **Defect-backed tests:** flag hollow tests (still pass with production code
  stubbed out) or missing tests for High-ranked risks.
- **Standards gap:** if a house rule should have prevented a finding, feed it
  back with `standards-feedback`.
