---
name: pr-brightscript-map-check
description: Check a Hosanna UI branch or PR for TypeScript-to-BrightScript transpiler mistranslations by building Roku output, mapping changed PR lines through generated .brs.map source maps, and reviewing the mapped BrightScript. Use when the user asks to inspect generated BrightScript for a PR, verify transpilation/source maps, do a Roku safety guard, or check changed TypeScript against generated BrightScript.
---

# PR BrightScript Map Check

## Goal

Run an extra Roku safety pass for a Hosanna UI PR: identify changed TypeScript lines, map them to generated BrightScript through source maps, and inspect the generated code for obvious mistranslations.

Default to read-only inspection of the repository. Do not edit source files, reset branches, clean the worktree, post PR comments, or commit unless the user explicitly asks.

## Workflow

1. Confirm context:
   - Run `pwd`, `git status --short --branch`, and inspect the requested PR/base.
   - Preserve user changes. Do not run destructive git commands.
   - If the request names a GitHub PR, determine its base branch from GitHub metadata or `gh pr view`.

2. Determine the comparison base:
   - Prefer the PR base branch.
   - Otherwise infer in this order: upstream merge-base, `origin/main`, `origin/master`, `main`, `master`.
   - Use three-dot comparison (`<base>...HEAD`) for changed files and changed line ranges.

3. Build generated Roku output:
   - Bootstrap the local toolchain using `docs/monorepo.md`. In `hosanna-ui`, run `npm run generate` if generated TypeScript may be stale.
   - Use the private `rigs/` host or the relevant application host. For `rigs/`, follow `rigs/README.md` setup, then run these commands from the repository root:

     ```sh
     node scripts/monorepo.mjs link-consumer "$PWD/rigs"
     npm --prefix rigs run generate
     npm --prefix rigs run build:roku
     ```

   - For another host, use its documented Roku build command and confirm its installed SDK uses the framework revision under review.
   - If the task is specifically about local compiler changes, first follow the separate `../hosanna-transpiler` guidance to build and install its compiler into the selected host, then rebuild that host.
   - If the host build fails, report the failure before doing generated-code review. Build output must include `.brs.map` files for the reviewed source.

4. Map changed TypeScript to generated BrightScript:
   - Prefer the bundled helper:

     ```sh
     node .agents/skills/pr-brightscript-map-check/scripts/inspect-pr-brightscript.js --base <base> --map-root rigs/platforms/roku/src/components
     ```

   - Run the helper from the framework checkout. It reads `git diff --unified=0 <base>...HEAD`, scans the supplied map directory, and prints BrightScript snippets for generated lines mapped to changed TypeScript lines.
   - For another host or output directory, pass its generated map directory with `--map-root <dir>`.
   - To include uncommitted local edits after rebuilding, add `--include-worktree`.
   - If maps are missing, verify the host's compiler configuration emits `.brs.map` files, then rerun its Roku build command.

5. Review mapped generated code:
   - Compare each generated snippet with the original TypeScript intent.
   - Inspect nearby TypeScript and BrightScript context when a mapped line is too narrow.
   - Focus on likely runtime defects, not cosmetic output differences.

6. Check SceneGraph platform boundaries in changed TypeScript:
   - Shared Hosanna UI code must interact with SceneGraph only through the Roku SceneGraph/SGNode APIs.
   - Flag checks for concrete node implementation details or function existence on SG nodes, including `typeof node.someMethod === 'function'`, optional calls to non-shared SG methods, `'someMethod' in node`, or casts from shared code to web-specific SG classes.
   - Flag web-only hooks, flushes, IndexedDB/browser APIs, or direct `WebSG*` / `WebRo*` implementation dependencies leaking into shared `src/hosanna-ui/**` callers.
   - Confirm platform-specific fixes live in the appropriate platform layer, for example `WebSG*`, `WebRo*`, or web device/filesystem classes for web behavior, and Roku bridge/BrightScript code for Roku behavior.
   - If the PR introduces a pattern that should be rejected globally, recommend implementing lint checks in `packages/eslint-plugin` and compiler checks in the separate `../hosanna-transpiler` repository. Shared diagnostic/API metadata belongs in `packages/supported-apis`.

## Mistranslation Heuristics

Look especially for:

- Optional chaining, optional calls, and nullish coalescing that become unsafe BrightScript access.
- Dynamic property access, computed keys, `Object.keys`, `for...in`, `for...of`, and array-like iteration.
- Closures, arrow functions, promise callbacks, `.then()` handlers, and anonymous functions crossing Roku boundaries.
- Getter/setter access that should become `get_foo()` or `set_foo(...)`.
- `this` translation to `m`, especially inside nested functions or callbacks.
- `undefined`, `null`, `NaN`, `Infinity`, truthiness, and invalid sentinel handling.
- Ternaries or boolean expressions that introduce undefined temporary variables.
- Type guards, `typeof`, SG node duck-typing, and function existence checks, especially when used to discover optional platform methods on SG nodes.
- Framework callers depending on concrete platform implementation details, including `WebSG*`, `WebRo*`, browser storage, IndexedDB, DOM, or filesystem persistence hooks.
- Web-only bug fixes placed in shared SceneGraph callers instead of the web SceneGraph/device implementation layer.
- Imports, generated struct references, or code stripped by platform build flags.
- Compiler directives hidden behind helpers, aliases, ternaries, or runtime global
  lookups. Require direct flag-only `if` conditions, with runtime checks nested
  inside; verify branch elimination in generated BrightScript. Returning literal
  booleans from a compiler-gated helper still leaves its caller branching at runtime.
- Function pointer serialization, async command handlers, and remote debug/logging bridges.

## Output

Lead with actionable findings. Use this shape:

```text
Findings
- [P1/P2/P3] Short title
  Source: /absolute/path/to/source.ts:line
  Generated: /absolute/path/to/generated.brs:line
  Problem: concrete mistranslation or runtime failure mode.
  Trigger: exact condition or user flow.
  Fix: minimal practical correction.
  Test: focused test or compiler fixture, if relevant.
```

If no clear issue is found, say:

```text
No obvious BrightScript mistranslations found in mapped PR lines.
```

Then include:

- Base ref used.
- Build/check commands run and their result.
- Number of changed TypeScript files and mapped generated snippets reviewed.
- Any important unmapped files or missing maps.
- Residual risk, limited to unmapped generated code or code paths that require Roku runtime validation.
