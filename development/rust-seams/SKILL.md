---
name: rust-seams
description: Use before designing, implementing, or refactoring a Rust / Axum modular monolith. Aligns Workspace dependency graph, type-driven modeling, stateless decoupling, bounded I/O, low reader load, and compile-time/CI gates.
disable-model-invocation: true
metadata:
  language: en
  translation_of: rust-seams-cn
  version: "0.1.2"
---

# Rust Seams: Modular Monolith Architecture Principles & Engineering Baseline

## 1. Design backwards first

- **Expose risks before coding**: Invert First—derive structure backwards from failure modes, invariants, concurrency hazards, and external contracts.
- **Strip technical complexity out of business domains**: Split shared technical capabilities into focused `primitives/*` (or `kit/*`) sub-crates (real reuse ≥ 2) and keep module adapters Thin Glue; leverage mature ecosystem components instead of hacking frameworks.

## 2. Seams, abstractions & modeling

- **Lock module seams with the compiler**: Keep Workspace dependencies strictly inward (e.g. `server/worker → protocols/adapters → modules → domain`, with outer layers and module adapters consuming `primitives/*` or `kit/*` on demand), default to `pub(crate)` with a minimal `pub` surface, and keep `domain` pure with zero I/O.
- **Keep abstractions right-sized and transactions explicit**: Define narrow capability Ports only at I/O boundaries (static dispatch first) and pass transaction scopes explicitly; use DDD for complex write paths, Transaction Script for supporting domains, and direct Read Model queries for reads. Keep boring code when it is clear and local; distrust indirection that removes neither branches nor invalid states.
- **Eliminate invalid states with types and ratchet comprehension with concepts**: Parse, Don't Validate at boundaries; use Newtypes / ADTs / Typestate, SSOT, small aggregates, ownership-first, and Single Writer internally. Avoid scattered `private` helpers—elevate implicit rules into explicit domain concepts and types (Ubiquitous Language) as a ratchet for comprehension and safe reuse.

## 3. Runtime decoupling & resilience

- **Build the monolith to distributed standards**: Keep zero cross-module implementation coupling and schema-per-module; use `#[non_exhaustive]` versioned Events for cross-module writes and local Read Models for reads; stay Stateless First with end-to-end idempotency + Transactional Outbox.
- **Enforce bounded I/O and static middleware**: Equip external I/O with explicit Timeouts, rate limits, backpressure, graceful shutdown, and retries only for safe operations; never hold locks across `.await` and offload blocking/CPU work to `spawn_blocking`. Compose `tower::Layer` / `Extractor` / `tracing` statically, map `thiserror` → RFC 9457, and inject Fail-Fast Config with `Secret`-wrapped sensitive fields.

## 4. Reader load & CI closure

- **Minimize reader load**: Reduce layers to trace between question and answer, and eliminate hidden or mutable state held in mind; follow Rust `Locality of Behavior`, keeping functions readable in one screen (≤ 50 lines) with low cyclomatic complexity.
- **Enforce zero broken windows in CI**: Apply `#![forbid(unsafe_code)]` + deny panic/unwrap on production targets; run `fmt / clippy / test / cargo-deny` + dependency-graph gates in CI; cover pure logic with unit tests and adapters with real-dependency Contract Testing.
