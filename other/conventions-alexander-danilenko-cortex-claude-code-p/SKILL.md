---
name: conventions
description: "Apply these opinionated Go conventions whenever writing, reviewing or restructuring Go code: packages named for the domain they serve instead of layer folders, domain types that guard their own invariants, small interfaces declared by the consumer at I/O boundaries, constructors that return concrete types, wiring by hand in main, layering enforced by an import rule, standard library first, errors returned and wrapped instead of panics, table-driven tests with hand-written fakes, golden files, and a `make check` gate (strict golangci-lint, race detector, dependency allowlist, vulnerability and dead-code checks) that the agent must pass and never weaken. Use it for any Go work: a new service or CLI, a new package, a refactor, a review, or a question about where code belongs."
---

# Go

House conventions for Go. Apply them to code you write or change; do not restyle untouched files unless asked. In an existing repository, its own layout and naming win over this skill: match what is there.

Read [references/architecture.md](references/architecture.md) when you create a package, decide where code belongs, add an external system, or set up the import rule.

Read [references/safeguards.md](references/safeguards.md) when you set up a project's gates, when a gate fails, or before you add a dependency, a package, an interface or a goroutine.

The examples use one made-up ordering service so the pieces fit together; the conventions apply to any domain.

## Guiding principles

- **Optimize for the reader.** A few obvious lines beat one clever line. Every exported name has a doc comment that says what it does in plain English.
- **Idiomatic Go decides.** Follow Effective Go, the Go Code Review Comments and the standard library's own style. Do not import another stack's shape (layer folders, a `Dto` or `Impl` suffix, an `I` prefix, one class per file): Go already has a way to say each of those things.
- **Standard library first.** `net/http`, `encoding/json`, `database/sql`, `log/slog`, `flag`, `slices` and `maps` cover most needs. A new dependency needs a reason, such as a capability the standard library lacks (a database driver, a YAML parser).

## Grow structure, do not start with it

Structure answers a problem the code already has. Adding it early costs every reader a hop for nothing.

1. **A small tool**: `package main`, a few files named by subject.
2. **Business rules appear**: move them into `internal/<domain>` with the types they act on, free of I/O.
3. **An external system appears** (database, API, queue), or a test needs to replace one: declare a small interface where it is used and put the implementation in its own package.

## Packages

- **Name a package for what it provides**: `order`, `billing`, `postgres`, `stripe`. Not for a layer or a kind: no `domain`, `application`, `infrastructure`, `models`, `services`, `utils`, `common`.
- **The package name is part of every name in it.** Write `order.Service`, `order.Store`, `order.New`, `postgres.OrderStore`; not `order.OrderService` or `application.PlaceOrderService`.
- **A domain package holds the whole concept**: its types, their rules, the service that runs its use cases, and the interfaces that service needs.
- **Layering is an import direction, not a folder**: domain packages import no I/O packages and no adapters; adapters import the domain; `main` imports everything. A lint rule enforces it (see the reference).
- Everything except `main` lives under `internal/`.

## Files

A file is a topic, named for its subject in lowercase: `order.go` (the type, its status constants, its errors), `service.go`, `store.go`, `money.go`. Related types share a file; split one when it grows past a few hundred lines or gains a second topic. Underscores are for what the toolchain reads (`_test.go`, `_linux.go`) and for a multi-word subject (`line_item.go`).

## Domain types

The domain is where the code's meaning lives, so put behavior on the types. A struct of exported fields with the rules in a service elsewhere lets any package build an invalid value.

```go
// Order is one customer's purchase. Build one with New.
type Order struct {
 ID     ID
 Items  []Item
 status Status
}

// New returns a pending order. An order needs at least one item.
func New(id ID, items []Item) (Order, error) {
 if len(items) == 0 {
  return Order{}, ErrNoItems
 }

 return Order{ID: id, Items: items, status: StatusPending}, nil
}

// Status reports where the order is in its life cycle.
func (o *Order) Status() Status { return o.status }

// Cancel cancels the order. Only a pending order can be cancelled.
func (o *Order) Cancel() error {
 if o.status != StatusPending {
  return ErrNotCancellable
 }

 o.status = StatusCancelled

 return nil
}

// Total is the sum of the items. It is computed, never stored, so it always
// matches them.
func (o *Order) Total() Money { ... }
```

- **Constructors validate** and return an error; a state change is a method that checks its own precondition.
- **Unexport a field that an invariant protects** and give it an accessor named for the field (`Status()`, not `GetStatus()`). Fields with no rule stay exported.
- **A value derived from other fields is a method**, not a second field that can drift.
- **Give a meaningful value its own type**: `type ID string`, `type Money struct{ ... }`. The compiler then stops a customer ID being passed as an order ID.
- **A set of values is a named type with constants.** Use `string` when the values cross a boundary (the constant is the wire spelling); for an `int` set, start at `iota + 1` so the zero value means "not set" instead of silently being the first option.
- **Domain errors live in the domain package**: `var ErrNotCancellable = errors.New("order can no longer be cancelled")`, or a struct type when the caller needs data from it.
- **Wire shapes stay out.** A struct with `json` or `db` tags that mirrors a request, response or row belongs to the adapter that speaks that format, with a plain function converting it to the domain type.

## Interfaces

- **The consumer declares the interface**, with only the methods it calls. `order.Service` needs to load and save orders, so `order.Store` is declared in `order`; the `postgres` package just has a type with those methods.
- **Only at a boundary**: I/O, time, randomness, or a real second implementation. Not for a type with one implementation that a test can use directly.
- **Accept interfaces, return concrete types.** `postgres.NewOrderStore` returns `*postgres.OrderStore`.
- **Document the contract on each method**, including how "not found" differs from a failure.
- **An optional dependency is a no-op implementation, not nil.** A nil pointer stored in an interface does not equal nil, and every caller would need a nil check. Provide `order.NopNotifier{}`, as the standard library does with `io.Discard`.

```go
// Store loads and saves orders.
type Store interface {
 // Find returns the order with id, or ErrNotFound when there is none.
 Find(ctx context.Context, id ID) (Order, error)
 // Save inserts the order, or replaces the one with the same ID.
 Save(ctx context.Context, o Order) error
}
```

## Services

A service runs the use cases of its package: it loads domain values, asks them to do the work, and saves the result. Rules stay on the domain types; the service only orchestrates.

```go
// Service runs the order use cases.
type Service struct {
 store    Store
 payments Charger
 notify   Notifier
}

// NewService returns a Service that uses the given dependencies.
func NewService(store Store, payments Charger, notify Notifier) *Service {
 return &Service{store: store, payments: payments, notify: notify}
}

// Cancel cancels the order and refunds any payment taken for it.
func (s *Service) Cancel(ctx context.Context, id ID) error {
 o, err := s.store.Find(ctx, id)
 if err != nil {
  return fmt.Errorf("cancel order %s: %w", id, err)
 }

 if err := o.Cancel(); err != nil {
  return err
 }

 return s.store.Save(ctx, o)
}
```

- Dependencies come in through the constructor, never from package-level state.
- A method is named for the use case (`Place`, `Cancel`), not `Run` or `Execute`.
- Pass plain parameters. Introduce a parameter struct (`PlaceParams`) when a method needs more than three or four values or has optional ones.

## Wiring

`main` is the only place that knows which implementation backs each interface. Build the values in plain code, top to bottom; no DI container. `main` itself only calls `run` and turns its error into an exit code, so the program can be tested by calling `run`.

```go
func main() {
 if err := run(os.Args[1:], os.Stdout, os.Stderr); err != nil {
  fmt.Fprintln(os.Stderr, err)
  os.Exit(1)
 }
}
```

## Errors

- **Return errors; do not panic.** The only panics are startup checks on bundled assets (`template.Must`, an embedded file), where failure is a build-time bug.
- **Early-return guards.** Handle the error right after the call; the happy path runs down the left margin.
- **Wrap with `%w` when you add context** (`fmt.Errorf("charge order %s: %w", id, err)`); return as is when the inner message already says enough. Check with `errors.Is` / `errors.As`.
- **Translate at the boundary.** An adapter turns its own "no rows" into the domain's `ErrNotFound`; a handler turns domain errors into status codes. No `sql.ErrNoRows` in a service.
- **Return the zero value with the error**, never a half-built result.

## Code style

- **Comments explain why**, not what the next line does.
- **No stateful globals.** Package-level `var`s hold only immutable shared values: compiled regexps, parsed templates, sentinel errors.
- **`context.Context` is the first parameter** of every call that does I/O, passed down from `run` or the request.
- **Nil versus empty is a decision.** When a nil slice and an empty one mean different things, say so in a comment at the producer and the consumer.
- **Short names in short scopes** (`o`, `err`, `ctx`); a fuller name when the scope is long or the type does not say enough.

## Tests

- **Test domain rules directly**, with no fakes: they are plain values and methods.
- **Black-box by default**: `package order_test`, through the exported API. An in-package test only for an unexported helper worth testing on its own.
- **Table-driven with `t.Run`** for many cases of one behavior, a sentence for each case name, and failure messages in the form `F(input) = got, want want`.
- **Hand-written fakes** for the interfaces a service needs, declared in the test file: a struct with canned answers and fields that record calls. No mocking library.
- **Golden files for output contracts** (a report, an API response): byte-compare with `testdata/*.golden`, and a `-update` flag rewrites them so the diff is reviewed.

## Safeguards

The gates, not these instructions, are what keep the code sound: `make check` runs the linter, the race detector, the vulnerability scan and the dead-code check, and CI runs the same command. The files are in `assets/`; the reference says how to install them.

- **Done means `make check` passes**, and the report shows its output. In a project without the gates, offer to install them, and until then run `go build ./...`, `go vet ./...` and `go test -race ./...`.
- **Fix the code, never the gate.** Do not add `//nolint` or `t.Skip`, delete or loosen a test, regenerate a golden file, or edit `.golangci.yml`, the `Makefile` or CI to get a pass. If the gate is wrong, stop and ask.
- **Every behavior change comes with a test** that fails without it. No tool can tell whether the behavior is the right one; the test is the only record.
- **Stop and ask** before a new dependency, a new package, a change to an exported API or wire format, or new concurrency. In an unattended run, leave those undone and list them.
- **Earn every abstraction.** An interface, a package, a generic, an option or a goroutine needs a reason that exists in the code today. Write the direct version first; three similar cases justify a shared one.
- **Keep the diff the size of the task.** No drive-by refactors, no renames of untouched code, no "while I am here".

## Tooling

Formatters are `gofumpt` and `goimports`; `make fmt` runs both. A doc comment starts with the name it documents (`// StatusPending means ...`), which the linter checks. Use `gopls` through the LSP tool when it is available (definition, references, implementations of an interface) before text search.
