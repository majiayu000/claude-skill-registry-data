---
name: practice-lua
description: 'Use when writing, reviewing, or refactoring Lua code, tests, or rockspecs. Not for build tooling or editor setup.'
---

# Lua practice

Autonomy: Within the requested scope and this skill's authority, decide routine details from evidence, act and verify without asking permission. Ask only when a material decision cannot be inferred or a required checkpoint applies. Respect read-only limits and explicit stops.

This skill lists the Lua 5.5 changes an agent would miss, marked by version, and the formatter, linter, type checker, and test runner to pick.

## Before you write

Grounded on 2026-12-12 against Lua 5.5.1, StyLua 2.6.0, selene 0.33.0, lua-language-server 3.19.2, busted 2.3.0, and Teal 0.24.8.

Read the required Lua version in `*.rockspec` and the install docs, `runtime.version` in `.luarc.json`, and `stylua.toml`, `selene.toml`, `.busted`, and `luarocks.lock` when they exist. The project pin wins: never raise an interpreter, tool, or rock version unasked, and never emit syntax newer than the pinned interpreter accepts. You change only the `.lua` files and project files the task names, and you touch no remote system. Done means the gates pass or each failure is reported with its output.

## Picks for new code

| Job | Pick | Replaces | Why |
|---|---|---|---|
| Formatter | `stylua` | ad-hoc formatting | covers Lua 5.1 through 5.4, LuaJIT, Luau, and CfxLua; `stylua --check .` gates CI; enable `[sort_requires]` only when the project wants sorted requires |
| Linter | `selene` | `luacheck` | released 2026-11-30 (0.33.0); checks calls to standard-library functions against the configured std, which luacheck cannot do (luacheck knows only that library fields exist and can be written to); configure std and [lints] (allow, warn, or deny) in selene.toml |
| Type checker | `tl` (Teal) | LuaLS diagnostics alone | strict types for `.tl` files and lax checks for `.lua`, and the output is plain Lua; `tl check` takes file arguments; keep LuaLS for editor diagnostics |
| Test runner | `busted` | hand-rolled assert scripts | finds `*_spec.lua` by default; `--output=TAP` or `--output=json` for CI; tag slow groups with `#tags` and select them with `-t` |
| Property testing | parameterized `busted` cases | `lua-quickcheck` | `lua-quickcheck` has no release, and its last commit is 2022-01-30 |

Picks cover new code and projects. In existing projects, follow the project's choice, say so once, and do not migrate unasked.

## What changed

Rows marked 5.5 apply only when the pinned interpreter is Lua 5.5.1 or later. Lua 5.3 and 5.4 changes are known to agents and are not listed.

| Change | Stale form | Current form | Since |
|---|---|---|---|
| Shared globals | bare `count = 0` | `global count = 0`; `global` is a reserved word from 5.5. StyLua 5.5 syntax support is unconfirmed on 2026-12-12, so keep `global` declarations on their own lines and confirm the formatter keeps them | 5.5 |
| Names in a `global` block | an undeclared name in a block that holds a global declaration, relying on the chunk's implicit global * preamble | the preamble is void inside any block with a global declaration, so an undeclared name is a compile error; declare each name with local or global | 5.5 |
| Numeric `for` control variable | `for i = 1, n do i = i - 1 end` | read only; copy to a local first: `local j = i` | 5.5 |
| Error objects | `error(nil)`, or treating a `nil` error as a signal | string errors, since 5.5 replaces a `nil` error object with a string: `assert(ok, "socket closed")` | 5.5 |
| GC tuning | `collectgarbage("incremental", pause, stepmul)` | `collectgarbage("param", "pause", 200)`; the mode options switch mode and no longer set parameters | 5.5 |
| Known-length arrays | `t[#t + 1]` growth in a loop | `local out = table.create(n)` | 5.5 |
| Finalizer setup (any version) | `setmetatable(t, mt)` and then `mt.__gc = f` | set `mt.__gc = f` first, then call `setmetatable(t, mt)`; a `__gc` field added later never marks the object, a finalizer cannot yield, and an error inside one only produces a warning | all versions |

## Check the work

On an untrusted checkout, such as a contributor pull request, read the build, test, and task scripts first. Run them only with the user's consent or in a credential-free sandbox: they run project code with your process access, and a timeout bounds only duration.

Run each command under `timeout`, preferring the project's test task when one exists. Run them in this order: format, lint, type-check, test.

```sh
timeout 120 stylua --check .
timeout 180 selene .
timeout 180 lua-language-server --check=. --checklevel=Warning
timeout 120 sh -c 'find . -name "*.tl" -print0 | xargs -0 -r -n1 tl check'
timeout 300 busted
```

## Keep this skill current

When the grounding date is over 90 days old or a command fails as written, open the release pages in references/versions-and-sources.md, correct the facts, and update the date.

## Reach for more only when

| File | Load when |
|---|---|
| `references/practices.md` | the task reviews existing code or designs a public API |
| `references/common-failures.md` | a build, test, or run fails and the cause is not yet known |
| `references/security.md` | the task handles untrusted input, authentication, secrets, cryptography, deserialization, file paths, or subprocesses |
| `references/concurrency.md` | the task adds threads, async tasks, shared state, locks, channels, or cancellation |
| `references/performance.md` | the task optimizes a measured hot path |
| `references/testing.md` | the task writes or repairs tests |
| `references/versions-and-sources.md` | the task refreshes the pins or checks where a fact came from |
