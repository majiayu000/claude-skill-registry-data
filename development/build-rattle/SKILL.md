---
name: build-rattle
description: Build complete applications in Anthropic's Rattle from the user's requirements, or extend, test and review an existing Rattle project. Use for Rattle .rt code, AnTT contracts and proofs, and Rattle Bazel targets. Excludes the R data-mining GUI.
license: MIT
---

# Build applications in Rattle

Use the user's idea, specification or existing repository as the project. For a build request, implement the full requested behavior through the real interface. Keep going after planning, scaffolding and the first passing test. For a narrower request, such as a design or review, stay within that scope.

## Understand the request

- Read the project instructions, existing build files, code and tests before selecting a design. Preserve work already in progress and existing public behavior unless the user asks to change it.
- If the user has not described the desired application, ask what it should do. Otherwise use what they have provided. Resolve routine choices using the project conventions. Ask about a missing decision only when it changes the outcome materially.
- For each required behavior, identify the starting state, user action, observable result and failure behavior. Use these to drive implementation and acceptance checks. Keep track of unfinished requirements across work sessions.
- The chapters under `references/` are optional sources. Read only the parts needed. Their examples illustrate techniques. Let the user's requirements determine the product, interface and data model.

## Establish the build environment

1. Locate `MODULE.bazel`, `BUILD.bazel`, `.bazelversion`, the project's pinned Rattle revision and the selected dialect. Check the host and existing toolchain before starting a costly bootstrap. The [setup chapter](references/setup.md) covers the guide's x86-64 Linux and AVX2 target.
2. For a new project, create its own Bazel module, targets, dependencies and source tree. Resolve the compiler path against the actual workspace. The guide uses a sibling checkout with `rattle/build/rattle` under its upstream root. Use the project's revision when it differs from [the guide's baseline](https://github.com/anthropics/rattle/tree/3237c1496bb7566637d2bacf51c67d8c984d4e56).
3. Check the actual library and platform support for the required interfaces. A Rust crate, API or compiler flag may be unavailable in Rattle. Use the [language guide](references/language.md) and [source map](references/reference.md). Preserve the requested language and behavior. If an essential capability is unavailable, identify the precise gap and complete the independent parts. Ask before changing the requested platform or replacing part of the application with another language.

Rattle is an unaudited research preview. Compile trusted inputs in isolation and keep it out of live deployments.

## Implement the application

- Start from [application design](references/architecture.md) when choosing module boundaries. Separate domain decisions from external effects. Cover the actual input, state, integration and output requirements, including initialization and recovery where appropriate.
- Wire up a working path from the user's action through the domain logic to the visible result. Make invalid input produce a predictable failure before irreversible effects. Exercise the path and then complete the remaining requirements. Replace temporary stubs with real integrations. Identify any dependency that still prevents an integration from running.
- Use plain Rattle for logic with functional contracts. Use its Rust dialect for adapters where appropriate, and document which behaviors still depend on runtime checks. The [application walkthrough](references/slotplan.md) shows how separate targets fit together.
- For stateful work, check what crosses calls, what must survive a restart, and what concurrent or repeated actions may change. Define ordering, ownership and partial failure behavior where relevant. Test transitions at the scope where the user observes them.

## Specify and prove the important properties

- Use `requires` for facts a caller can establish. Validate external inputs in the program. Use `ensures` for results and changed state. Apply `#[total]` where termination and absence of panics are required. See [contracts](references/contracts.md).
- Identify a plausible wrong implementation. Could it satisfy every clause? Strengthen the specification where the user's intent is missing. Check composition separately, especially when each call could be locally valid. See [contract experiments](references/experiments.md).
- Put reusable mathematical definitions in `specs/Lib.antt` and proof choices in `proofs/Lib.antt` following the crate layout. For loops, relate processed work and remaining work to the intended result. Supply missing invariants and decreasing measures in `proofs/Invariants.antt` as needed.
- For an open goal, read the generated name, context and failing branch. Look for a counterexample before editing proof hints. In `Some LIMIT ↦`, the name may bind a fresh variable. Require explicit equality when matching a specific value. See [AnTT proofs](references/proofs.md).
- Keep the user's guarantees intact. Never hide a failure by disabling proof checks, adding an axiom, weakening a postcondition or strengthening a precondition to exclude a required input.

## Test and deliver

1. Identify actual labels in the project. Use the corresponding `bazel build` and `bazel test` targets. Where available, `bazel run //path:name.dev -- --only function` gives faster feedback during development. Confirm the normal build separately.
2. Test the real application through its user-facing interface. Compare outputs and state changes against the acceptance criteria, including boundaries and failures. Where useful, compute expected results using an independent model. Reproduce defects, add regression tests, fix them and rerun the affected checks.
3. Review every requested behavior against evidence. Check that a fresh user can configure, build, run and test the project from its own documentation. Include required configuration and startup files. Omit secrets. See [build review](references/review.md) and [release review](references/release.md).
4. Deliver the working files and exact commands. State what ran, what the compiler established, what tests observed and what remains unverified. If the toolchain is unavailable, continue useful implementation and independent checks, then give the exact pending command and prerequisite. A model result cannot establish an AnTT proof.

For handoff or review, see [working with coding agents](references/agents.md). The [source repository](https://github.com/Devanshupardeshi/understanding-rattle) contains the reference implementation and its own checks. Use the target project's paths and test commands for the user's application.
