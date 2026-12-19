---
name: rails-active-support
description: "Use when designing, implementing, reviewing, testing, or optimizing Rails Active Support primitives, including core extensions/loading, ActiveSupport::Concern, class_attribute, CurrentAttributes, callbacks, Notifications instrumentation, time/date semantics, inflection, and reusable Active Support utilities."
license: MIT
---

# Rails Active Support Engineering

## Purpose

Treat Active Support as a reusable framework foundation, not as a miscellaneous bag of convenience methods.

Active Support provides Rails utility classes, Ruby extensions, and cross-cutting framework primitives. The current Rails guides document both selective core-extension loading and an instrumentation API; current APIs also cover Concern composition, inheritable class attributes, and request-scoped CurrentAttributes.

This skill owns:

- core extension/loading boundaries;
- ActiveSupport::Concern composition;
- reusable class/module configuration;
- class_attribute inheritance and mutation semantics;
- CurrentAttributes and request/execution context;
- generic ActiveSupport callbacks;
- ActiveSupport::Notifications event contracts;
- time/date/time-zone utility boundaries;
- inflector/reflection use at security-sensitive boundaries;
- deterministic testing of Active Support primitives.

It composes with:

- rails-observability for operational telemetry and production diagnostics;
- ruby-concurrency for thread/fiber safety;
- rails-active-model and rails-active-record for model lifecycle behavior;
- rails-zeitwerk for autoloading and constant loading;
- rails-i18n for localized rendering and translation;
- rails-test-engineering for test boundaries;
- rails-security / rails-security for dynamic constantization, context isolation, and untrusted input.

## Activate when

- adding or changing ActiveSupport::Concern modules;
- introducing class_attribute or inheritable configuration;
- adding CurrentAttributes or request-scoped global context;
- creating custom ActiveSupport callbacks;
- instrumenting application code with ActiveSupport::Notifications;
- selecting or cherry-picking Active Support core extensions;
- changing Time.zone/date/time utility behavior;
- using Active Support inflection or constantize/safe_constantize;
- reviewing monkey patches/core extensions;
- debugging framework behavior caused by Active Support utilities.

Do not activate for a generic Ruby utility that does not use Active Support semantics.

## Repository inspection

Inspect before implementation:

1. Ruby/Rails/Active Support versions;
2. existing Active Support imports and initializers;
3. current concerns and dependency relationships;
4. class_attribute/configuration conventions;
5. Current/current-user/request-context conventions;
6. callback definitions and lifecycle owners;
7. existing ActiveSupport::Notifications events/subscribers;
8. Time.zone and date/time conventions;
9. inflections and dynamic constantization;
10. rails-observability and logging conventions;
11. test helpers and isolation/reset behavior.

Search for an existing local abstraction before creating another concern, context object, instrumentation event, or configuration macro.

## Core extensions and loading

Active Support can be loaded selectively: active_support/core_ext/some_class, a specific extension file, all core extensions, or active_support/all. Rails applications normally load Active Support unless active_support.bare is configured.

Choose the narrowest loading boundary that is practical.

Prefer:

- existing Rails-provided loading in normal Rails application code;
- targeted requires in standalone Ruby libraries;
- explicit dependency declarations for gems that use Active Support outside Rails.

Avoid:

- requiring active_support/all inside a focused reusable library without a reason;
- assuming a core extension exists merely because it exists in a Rails application;
- creating duplicate monkey patches for a method already provided by Active Support.

Treat a core extension as a compatibility dependency.

## ActiveSupport::Concern
Use `ActiveSupport::Concern` for cohesive cross-cutting host traits; prefer explicit services when state or workflow grows. Do not build god concerns with hidden dependencies.

## class_attribute and reusable configuration
Use `class_attribute` for inherited class configuration with explicit owners, defaults, and copy-on-write for collections. Do not use class_attribute as hidden mutable global application state. Use explicit context for per-request/tenant state.

## CurrentAttributes and execution context
Keep `CurrentAttributes` small (request ID, authenticated actor, tenant, locale) with explicit setters and reset hooks; do not store domain aggregates or caches. Never assume CurrentAttributes automatically propagates into every background job, thread, or process boundary—pass explicit job arguments.

## ActiveSupport::Callbacks
Use generic callbacks only for clear lifecycle protocols (order, halting, failure semantics, test isolation); prefer explicit methods for business workflows, transactions, or network calls.

## ActiveSupport::Notifications
Use namespaced event names (`domain.operation`), bounded low-cardinality redacted payloads, and monotonic timing where elapsed accuracy matters. Compose with `rails-observability`. Do not use instrumentation as the business event bus. Never mutate authoritative state inside subscribers.

## Time and date semantics
Distinguish wall-clock timestamps (`Time.zone` / UTC persistence) from monotonic elapsed duration; handle DST transitions cleanly and never derive tenant/authorization identity from timezone choices.

## Inflection and dynamic constantization
Treat dynamic constantization as a security boundary: prefer an explicit allowlisted mapping for external values (`safe_constantize` only when missing constants are expected; keep autoloading with `rails-zeitwerk`). Test irregular inflections affecting routes or models.

## Security and concurrency
Guard against hidden shared state: reset `CurrentAttributes` per execution context, keep `class_attribute` defaults immutable per tenant, allowlist dynamic constant names, filter secrets/PII from notification payloads, and compose concurrency contracts with `ruby-concurrency`.

## Testing
Isolate and reset `CurrentAttributes`, `Time.zone`, inherited `class_attribute` state, and long-lived notification subscribers across examples. See `references/primitives-and-examples.md` for `HashWithIndifferentAccess`/`with_options` utilities and the `Billable` reference example.

## References

| Load when | Reference | Covers | Patterns |
|---|---|---|---|
| composing `ActiveSupport::Concern`, `class_attribute`, `CurrentAttributes`, or `Notifications` examples and utilities | [references/primitives-and-examples.md](references/primitives-and-examples.md) | Concern/config/context/timing rules, utilities, and `Billable` reference example | `active-support-concern-composition` |

## Agent review checklist
Verify loading boundary, Concern contracts, immutable `class_attribute` defaults, `CurrentAttributes` reset/job propagation, bounded callbacks/Notifications payloads, monotonic durations, allowlisted constantization, and isolated test state.

## Anti-patterns / failure modes
Requiring `active_support/all` unnecessarily in gems; god concerns; mutable `class_attribute` defaults shared across subclasses; putting domain aggregates in `CurrentAttributes`; mutating state or leaking secrets in notification subscribers; using wall-clock time for duration; constantizing untrusted input.

## Verification
Trace runtime/version -> loading boundary -> composition/configuration -> context isolation -> callback/instrumentation contract -> security review -> regression tests. Never claim isolation or instrumentation correctness without tests proving the lifecycle boundary.

## Source foundation
Rails sources (`active_support_core_extensions.html`, `active_support_instrumentation.html`, `ActiveSupport::Concern`, `ActiveSupport::CurrentAttributes`, `ActiveSupport::Notifications`, `Class`); composed with `rails-observability`, `rails-zeitwerk`, `ruby-concurrency`, `rails-active-model`, `rails-active-record`, `rails-i18n`, `rails-security`, and `rails-test-engineering`.

## Rails Active Support changes

For Active Support and cross-cutting Rails utility changes:
- inspect the Rails/Ruby/Active Support version, existing requires, concerns, class configuration, CurrentAttributes, callback definitions, Notifications events/subscribers, Time.zone conventions, inflections, dynamic constantization, observability, and tests before implementing;
- classify the boundary as loading, concern composition, inherited configuration, request/execution context, callbacks, instrumentation, time semantics, inflection, or framework testing;
- choose the narrowest Active Support API that satisfies the contract; do not use active_support/all inside focused reusable libraries without justification;
- keep ActiveSupport::Concern modules cohesive, document host contracts, and make dependencies explicit; do not create god concerns;
- treat class_attribute as inherited configuration, not mutable request/tenant state; control mutable defaults and test parent/subclass isolation;
- keep CurrentAttributes small and request/execution scoped; define setters, reset behavior, concurrency semantics, and explicit background-job propagation;
- never assume CurrentAttributes automatically propagates across background jobs, threads, or process boundaries;
- use ActiveSupport::Callbacks only for explicit lifecycle protocols; prefer explicit methods/services for significant business workflows and external side effects;
- define ActiveSupport::Notifications event names, payload schemas, cardinality, units, privacy, and subscriber ownership; notification payload is observational telemetry, not the business event bus;
- use monotonic timing when elapsed-duration accuracy matters and keep Time.zone/timezone choices separate from authorization or tenant identity;
- review Active Support inflection and constantization as compatibility/security boundaries; external type names require explicit allowlists;
- keep autoloading/constant ownership in rails-zeitwerk rather than hiding structural loading problems with dynamic constantization;
- isolate global/context state in tests and restore CurrentAttributes, timezone, inherited configuration, and subscriptions;
- never claim framework-state isolation, instrumentation correctness, or context propagation without tests proving the relevant lifecycle boundary.

## Reference example

```ruby
# See references/ for runnable snippets.
```
