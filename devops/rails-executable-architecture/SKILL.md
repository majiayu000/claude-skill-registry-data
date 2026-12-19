---
name: rails-executable-architecture
description: Establish machine-verifiable architecture constraints in a Rails project using ArchSpec.rb for vertical layer boundaries (cannot_use, must_be_empty, cannot_reference_constants, can_only_use rules with archspec_todo.yml ratcheted baselines) and Packwerk for horizontal domain boundaries (packs with enforce_dependencies, public API enforcement, constant-reference checks). Use when setting up architecture specifications, layer rules, domain package boundaries, or architecture drift prevention.
license: MIT
---

# Rails Executable Architecture

## Purpose

Convert prose architecture rules into machine-verifiable constraints that
fail CI when violated. ArchSpec.rb enforces **vertical layer boundaries**
(models cannot use controllers, jobs cannot reference `Current`, services
stay HTTP-agnostic); Packwerk enforces **horizontal domain boundaries**
(packs cannot reach into other packs' internals).

## Activate when

- a Rails project's architecture rules exist only in prose and drift
- a new file appears in a directory the architecture forbids
- a multi-domain monolith needs enforced package boundaries
- an agent repeatedly violates layer constraints that are only documented
- an architecture review needs executable evidence, not opinions

## Vertical vs horizontal

Use both tools together — they enforce different axes:

- **ArchSpec (vertical)**: rules about layers — presentation, application,
  domain, infrastructure. "Models cannot use controllers." "Jobs cannot
  reference `Current`." "Services must not call `render`."
- **Packwerk (horizontal)**: rules about domains — billing, catalog, auth.
  "The billing pack cannot reach into the catalog pack's internals."
  "Each pack's public API is the only entry point."

A simple monolith needs only ArchSpec. A multi-domain monolith needs both.

## ArchSpec rules

ArchSpec compiles rules in a single `Archspec.rb` without booting Rails.
Each rule binds a component (a file glob) to a constraint:

| Rule type | Enforcement |
|---|---|
| `cannot_use` | A component's files cannot reference the named components. `models.cannot_use :controllers, :forms` — models must not depend on higher layers. |
| `can_only_use` | A component's files can only reference the listed components. `queries.can_only_use :models` — query objects touch only models. |
| `must_be_empty` | A directory must contain no files. `api_controllers.must_be_empty` — serve HTML and JSON from the same controllers, no separate API namespace. |
| `cannot_reference_constants` | A component's files cannot reference named constants. `jobs.cannot_reference_constants "Current"` — background jobs receive explicit IDs, not thread-local state. |
| `cannot_call` | A component's files cannot call named methods. `services.cannot_call :render, :redirect_to, :params` — services are HTTP-agnostic. |
| `cycle` | Detect and reject dependency cycles between components. |

A reference template covering both ArchSpec and Packwerk lives in
[references/archspec-packwerk-template.md](references/archspec-packwerk-template.md).

A minimal Archspec.rb for a vanilla-rails project:

```ruby
architecture :vanilla_rails
todo "archspec_todo.yml"

component :jobs, in: "app/jobs/**/*.rb"
jobs.cannot_reference_constants "Current",
  because: "pass explicit context arguments to jobs instead of reading Current"
```

## ArchSpec presets

ArchSpec ships presets for common Rails architectures:

- `architecture :vanilla_rails` — requires `app/services/`, `app/forms/`,
  `app/policies/`, `app/decorators/`, `app/presenters/`, and
  `app/components/` to stay empty; domain logic lives in `app/models/`.
- `architecture :rails` — layered Rails with configurable controller API
  boundaries (`controller_api: %i[render redirect_to session cookies flash]`).
- `architecture :event_driven` — pub/sub boundary rules.

## archspec_todo.yml: the ratcheted baseline

A legacy codebase cannot adopt strict architecture rules overnight. The
`archspec_todo.yml` baseline solves this — the same shrink-only pattern as
`.rubocop_todo.yml`:

1. **Snapshot**: `archspec check` generates `archspec_todo.yml` with
   fingerprinted entries (rule, path, message, evidence — not line numbers,
   so the baseline survives refactors).
2. **Enforce**: new and modified code meets the full standard immediately.
3. **Shrink only**: CI runs `archspec check --check-todo`, which fails if
   resolved entries remain in the todo file (you must remove them) and
   blocks any PR that grows the baseline.

## Packwerk domain boundaries

Packwerk organizes a Rails monolith into packages (`packs/*/package.yml`)
with enforced boundaries:

- **`enforce_dependencies: strict`** — a pack cannot reference another
  pack's internal constants; only its declared public API is accessible.
- **`enforce_privacy: strict`** (with companion extensions) — a pack's
  implementation files are private; only `package.yml`'s `public_api`
  entries are reachable.
- **Acyclic dependency graph** — Packwerk rejects dependency cycles
  between packs.

Two operational caveats prevent false confidence:
1. Packwerk core checks only **constant-reference dependencies** —
   duck-typed objects passed between packs escape detection unless
   Sorbet signatures name the constant.
2. Flat `packs/` directories do not provide true load-path, routing, or
   table-prefix isolation. Combine Packwerk with mountable Rails engines
   (`isolate_namespace`) for genuine domain isolation.

Adopt Packwerk incrementally: start with `enforce_dependencies: false`
(visible but not blocking), fix the worst violations, then flip to
`strict` on one core boundary at a time.

## Repository inspection

Before establishing executable architecture:
- does `Archspec.rb` exist? What rules are already declared?
- does `archspec_todo.yml` exist? How large is the debt?
- does `packwerk.yml` exist? Are dependencies enforced?
- what are the current `app/` top-level directories and which ones does
  the architecture intend to keep empty?
- what are the existing packs and their `package.yml` public APIs?

## Agent review checklist

- [ ] `Archspec.rb` declares rules for the repository's architecture class
- [ ] `archspec_todo.yml` is generated and shrink-only CI check is wired
- [ ] Packwerk `enforce_dependencies` is set on at least one boundary
- [ ] No agent-created file appears in a directory the architecture forbids
- [ ] `archspec check --check-todo` passes in CI
- [ ] `packwerk check` passes in CI (when packs exist)

## Verification

- `ruby scripts/validate_skills.rb` passes
- The consuming project's `bundle exec archspec check` exits 0
- A deliberately misplaced file (e.g., a service in `app/services/` for a
  vanilla-rails project) fails `archspec check` with a reason

## Source foundation

- ArchSpec (archspecrb.dev): purpose-built to verify AI-written Rails code
  post-generation; docs explicitly list design judgments it cannot verify.
- Packwerk (Shopify): Rails monolith package system with constant-reference
  dependency checking.
- GitClear 2026: 35% drop in cross-file function connectivity in
  AI-authored changes — executable boundaries counteract connectivity erosion.

## Failure modes and avoidance

- **Baseline abuse**: an agent adds violations to `archspec_todo.yml`
  instead of fixing them. Avoided by `--check-todo` CI enforcement.
- **Preset mismatch**: a Vanilla Rails preset applied to a project that
  legitimately uses layered architecture. Avoided by inspecting the
  repository's existing structure before selecting a preset.
- **Packwerk false confidence**: duck-typed cross-pack references escape
  detection. Avoided by combining with Sorbet signatures on public APIs.
- **Cycle whack-a-mole**: fixing one cycle creates another. Avoided by
  the `cycle` rule failing CI on any cycle, not just the reported one.

## References

- [ArchSpec + Packwerk template](references/archspec-packwerk-template.md)
  — reference configurations for both tools, with vanilla-rails and
  layered-rails ArchSpec variants and a Packwerk package.yml example.
