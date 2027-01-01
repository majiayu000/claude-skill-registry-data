---
name: leo-codebase-design
description: Deep-module vocabulary. Use to design or improve a module's interface, place a seam, or make code more testable or easier for agents to navigate.
---

# Codebase Design

**Adapted from:** MattPocock `codebase-design` (MIT, https://github.com/mattpocock/skills).

**Adapter:** read `.agents/leo.md` first; if it is missing, run `leo-setup`.

Design **deep modules**: a lot of behaviour behind a small interface, placed at a clean seam, testable through that interface. Use the terms below exactly, and not "component," "service," "API," or "boundary", so the language stays consistent.

## Glossary

- **Module**: anything with an interface and an implementation, at any scale: a function, class, package, or tier-spanning slice. _Avoid_: unit, component, service.
- **Interface**: everything a caller must know to use the module correctly: the type signature, plus invariants, ordering constraints, error modes, required configuration, and performance characteristics. _Avoid_: API, signature (both too narrow).
- **Implementation**: the code inside a module. Distinct from an adapter: a small adapter can have a large implementation (a Postgres repo), and a large adapter a small one (an in-memory fake).
- **Depth**: behaviour a caller or test can exercise per unit of interface learned. A module is **deep** when a large amount of behaviour sits behind a small interface, **shallow** when the interface is nearly as complex as the implementation.
- **Seam** _(Michael Feathers)_: a place where behaviour can change without editing in that place; the location where a module's interface lives. Where to put it is a separate decision from what goes behind it. _Avoid_: boundary (overloaded with DDD's bounded context).
- **Adapter**: a concrete thing that satisfies an interface at a seam; it names a role (the slot it fills), not what is inside.
- **Leverage**: what callers get from depth: one implementation pays back across N call sites and M tests.
- **Locality**: what maintainers get from depth: change, bugs, knowledge, and verification concentrate in one place. Fix once, fixed everywhere.

## Principles

- **Depth is a property of the interface, not the implementation.** A deep module can be built from small, mockable, swappable parts that stay outside its interface. It can have internal seams (private, used by its own tests) as well as the external seam at its interface.
- **Deletion test.** Imagine deleting the module. If complexity vanishes, it was a pass-through. If it reappears across N callers, the module was earning its keep.
- **The interface is the test surface.** Callers and tests cross the same seam. If you want to test past the interface, the module is probably the wrong shape.
- **One adapter is a hypothetical seam; two make it real.** Introduce a seam only when something actually varies across it.
- When designing an interface, ask whether you can reduce the methods, simplify the parameters, or hide more complexity inside. A shallow module (large interface, thin pass-through implementation) is the thing to avoid.

## Designing for testability

1. **Accept dependencies, don't create them.** `processOrder(order, paymentGateway)` is testable; a `processOrder(order)` that builds a `StripeGateway` inside is not.
2. **Return results, don't produce side effects.** `calculateDiscount(cart): Discount` is testable; an `applyDiscount(cart): void` that mutates `cart.total` is not.
3. **Keep the surface small.** Fewer methods mean fewer tests; fewer parameters mean simpler setup.

## Project patterns

Read `data-layer`, `frontend-runtime`, and `rules-files` from `.agents/leo.md` and follow the repo's existing feature layout: put adapters, business logic, and hooks where sibling features already put them, and name the seam in that layout's terms.

## Going deeper

- **Deepening a cluster given its dependencies**, see [DEEPENING.md](DEEPENING.md): dependency categories, seam discipline, and replace-don't-layer testing.
- **Exploring alternative interfaces**, see [DESIGN-IT-TWICE.md](DESIGN-IT-TWICE.md): spin up parallel subagents to design the interface several radically different ways, then compare on depth, locality, and seam placement.

**Subagent model:** see `leo-setup` (Subagent model).
