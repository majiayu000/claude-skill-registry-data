---
name: java-seams
description: Use before designing, implementing, or refactoring a Java / Spring Boot modular monolith. Aligns module dependency graph, type-driven modeling, stateless decoupling, bounded I/O, low reader load, and ArchUnit/CI gates.
disable-model-invocation: true
metadata:
  language: en
  translation_of: java-seams-cn
  version: "0.1.1"
---

# Java Seams: Spring Boot Modular Monolith Architecture Principles & Engineering Baseline

## 1. Design backwards first

- **Expose risks before coding**: Invert First—derive structure backwards from failure modes, invariants, concurrency hazards, and external contracts.
- **Strip technical complexity out of business domains**: Split shared technical and external-protocol capabilities into focused `kit/*` (or `primitives/*`) sub-modules (real reuse ≥ 2) and keep module adapters Thin Glue; leverage mature Spring Boot / Java ecosystem components instead of hacking frameworks.

## 2. Seams, abstractions & modeling

- **Lock module seams with Spring Modulith and ArchUnit**: Keep dependencies strictly inward (e.g. `adapter → application → domain` inside `services/*`, with outer layers and adapters consuming `kit/*` or `primitives/*` on demand); default to package-private and expose `public` only on module API packages; keep `domain` pure Java with zero Spring / JPA / MyBatis annotations or I/O.
- **Keep wiring disciplined and transactions explicit**: Define narrow capability Ports only at I/O boundaries with constructor injection (`final` fields, no field `@Autowired`), wiring external adapters explicitly via `@Configuration` + `@Bean`; place `@Transactional` only at application service boundaries with `readOnly = true` on reads, avoiding self-invocation traps and remote RPCs inside transactions (use `TransactionTemplate` for explicit atomic scopes). Use DDD for complex write paths, Transaction Script for supporting domains, and direct Read Model queries for reads; keep boring code when clear and local, and skip ceremonial `XxxService` / `XxxServiceImpl` pass-throughs.
- **Eliminate invalid states with Java 21 types and ratchet comprehension with concepts**: Parse, Don't Validate once at boundaries via `@Valid` and `record` compact constructors; model value objects and state machines with `record`, `sealed interface`, and exhaustive `switch`, keeping SSOT, small aggregates, immutability-first, and Single Writer. Avoid scattered `private` helpers and anemic DTOs—elevate implicit rules into explicit domain concepts and types (Ubiquitous Language) as a ratchet for comprehension and safe reuse.

## 3. Runtime decoupling & resilience

- **Build the monolith to distributed standards**: Keep zero cross-module implementation coupling and schema-per-module; use explicitly versioned Domain Events (e.g. Spring Modulith Events / Transactional Outbox) for cross-module writes and local Read Models for reads; stay Stateless First (no in-process mutable caches as source of truth) with end-to-end idempotency and same-transaction deduplication.
- **Enforce bounded I/O and native Spring cross-cutting**: Configure `RestClient` / `WebClient`, connection pools, and thread pools with explicit Timeouts, rate limits, backpressure, `server.shutdown=graceful`, and retries only for idempotent safe operations; avoid long `synchronized` pinning on Virtual Threads. Map errors uniformly via Filter / Interceptor + `@RestControllerAdvice` to native Spring `ProblemDetail` (RFC 9457); bind Fail-Fast Config with `@ConfigurationProperties` + `@Validated` (no scattered `@Value` / `System.getenv`) and exclude sensitive fields from `toString()` and logs.

## 4. Reader load & CI closure

- **Minimize reader load**: Reduce layers to trace between question and answer, and eliminate hidden or mutable state held in mind; co-locate code by business feature, keeping methods readable in one screen (≤ 50 lines) with low cyclomatic complexity.
- **Enforce zero broken windows in CI**: Run formatting, static analysis, ArchUnit / `ApplicationModules.verify()` dependency-graph gates, and dependency vulnerability checks in CI; cover pure domain logic with fast containerless JUnit 5 unit tests and verify Web / DB adapters via slice tests and Testcontainers Contract Testing (avoid brittle Mockito stubs).
