---
name: leo-simplify
description: Code simplification with preserve-functionality rules. Use when code is complex, hard to read, or has unnecessary abstraction.
---

# Simplify

**Adapted from:** Claude Code built-in `/simplify` intent.

**Adapter:** read `.agents/leo.md` first; if it is missing, run `leo-setup`.

Simplify code while preserving exact behavior: clarity changes only. If a function needs a comment to explain its middle section, that section wants to be its own well-named function.

## Rules

1. **Descriptive names.** `pendingRenewals`, not `list`; `hasExpiredTrial(account)`, not `check(c)`.
2. **Simplest thing that works.** No indirection, generics, or configurability for cases that don't exist.
3. **Small, single-purpose units.** Extract middle sections to well-named functions.
4. **Comments follow `leo-writing`.**

## Preserve functionality

- No behavior change: tests pass before and after.
- No API change: public interfaces stay identical.
- No performance regression: benchmark when it is critical.
- One change at a time, each verified on its own.
- Check before removing, extracting, or renaming: "unused" code may be a feature flag, a new file can create circular imports, and a rename needs a codebase-wide grep for callers.
- Check before adding: search the repository for an existing helper, constant, type, or user-facing sentence before writing a new one.

## Patterns

| Pattern | Before | After |
|---------|--------|-------|
| **Long function** | 100+ lines, multiple responsibilities | Extract to `calculateX`, `validateY`, `formatZ` |
| **Deep nesting** | `if (a) { if (b) { if (c) { ... } } }` | Early returns, guard clauses |
| **Primitive obsession** | `string` for email, phone, ID | `Email`, `PhoneNumber`, `OrderId` types (internal code only; a public signature stays identical) |
| **Data clumps** | `(accountId, userId, role)` everywhere | `RequestContext` object (internal code only; a public signature stays identical) |
| **Speculative generality** | `interface Config { retry?: ..., timeout?: ..., ... }` | Remove unused options; add when needed |
| **Duplicate logic** | Same validation in 3 places | Extract to `validateInput()` |
| **Repeated work** | The same file read, query run or value recomputed in a loop | Do it once and reuse the result |
| **Wrong altitude** | The same fix applied at each caller | Fix it once, at the shared helper or the source |
| **Restating comment** | A comment that changes only when the code beside it changes | Remove it. Keep comments that state what the code cannot show: a rule and who decided it, a fact about another system, what old data looks like, what a caller must not do, why something that looks wrong is right |

## Process

1. Pick a file or function with a complexity smell.
2. Run the tests that cover it, using the `test` command from `.agents/leo.md`, to set a baseline.
3. Apply the simplifications.
4. Run the scoped check once, before reporting: the `test` and `typecheck` commands from `.agents/leo.md`, in a subagent scoped to the target's package when the runner supports scoping. In the main thread, run `test` and `typecheck-changed` when it is set, otherwise the full `typecheck`.

**Subagent model:** see `leo-setup` (Subagent model).

## Standards

When `standards-router` in `.agents/leo.md` is set, read it, load only the files it routes to for this task, and cite rule IDs per `rule-id-convention` in findings and in the PR description. A deviation from a MUST rule names the rule and the reason where the deviation lives.

## Integration

Runs as stage 1 of `leo-gauntlet` and after green in `leo-tdd` (whose tests verify preservation), or standalone: "Simplify this file/module".
