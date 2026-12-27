---
name: writing-code
description: Write new code, from a package's first public API to a feature, module, class, function or CLI command. Use for JavaScript and TypeScript implementation, interface design and developer experience. Also use for fixes, refactoring and optimization. Skip independent usability studies, project naming and standalone copy.
when_to_use: >-
  Invoke for “Build a package from this brief”, “Add offline storage”, “Implement a spinner” or “Simplify this API”.
  Skip this skill for “Can a new contributor find the rule?” (synthetic-developer-testing), “Name this package” (project-naming) or “Rewrite the README” (project-marketing).
---

**Design the interface first.** Write the smallest call that solves the user's problem. Treat the source as a user interface for its next reviewer.

## Start with the caller

Read the brief, applicable `VISION.md`, examples and existing callers. Establish the audience, runtime and project responsibilities. For a new package, settle its name with the author first. Use project-naming for an open choice.

[Design the call](references/interfaces.md) and try a real variation. Remove setup and decisions the caller can delegate. **Default new public operations to async.** In JavaScript, start with `export async function`. Preserve required synchronous contracts.

## Write the implementation

**When an API appears to lack a capability, read and apply `build-or-reuse` before writing or extending a workaround.** Do this when the gap appears, even during a fix. Use the resulting decision about the owner and public API. If we maintain the provider and the change is in scope, implement and test the capability there, then use it directly from the caller. Verify the original request through the caller. Keep ordinary changes to project rules local.

- [Choose what to own](references/architecture.md). Use existing capabilities. Inline private helpers with one caller, even when called twice.
- [Design for human review](references/readability.md). Group statements by intent. Describe each public JavaScript operation in JSDoc.
- [Design failure paths](references/errors.md). Trust documented argument types. Separate failures with different remedies.
- [Choose the platform design](references/platforms.md) for browser size, server state or CLI feedback. Develop on the latest LTS and declare the lowest verified runtime requirement.
- [Plan timing and performance](references/performance.md) for timeouts, streaming, concurrency or hot paths.

## Verify the result

Run the project's formatter and checks. [Run Biome](references/readability.md#run-the-check) on the JavaScript or TypeScript you wrote. Review warnings in context. Leave project tooling intact.

Run the common call, the variation and the relevant tests. Verify a new async call returns a promise before awaiting it. For package APIs, install the distribution in a clean consumer project. Check types, tests and examples together, including code in chat.

Read the result again. Remove narration. Report the change and verification in the requested format. Keep compatibility changes, failed or missing checks, open decisions and any requested example visible.

For advice alone, leave files untouched. Use synthetic-developer-testing for independent DX studies, project-marketing for standalone copy and build-or-reuse for ownership audits.
