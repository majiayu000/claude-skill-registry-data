---
name: re0-style
description: "Fix code in a named change or file list so it matches the conventions its own repository already keeps: run the project's configured formatter and linter in fix mode through the project's own toolchain, then fix by hand what no tool decides (naming, import order, file layout, error style) toward the dominant pattern in neighbouring files, behavior preserved, and ask with counts where the repository keeps two competing conventions. Use for 'make this match the codebase', formatter or linter setup, naming consistency, or a style pass on a change under review. Acts only inside the change or files the person names."
---
Fix a named change or set of files to match the conventions its repository already keeps, changing style and nothing else.

## Goal & Workflow
Make scoped code match its repository's configured tools and neighboring file patterns without changing behavior, surfacing competing conventions with counts rather than silently picking.
1. **Pin scope & baseline:** use the named diff/files (for diffs, only changed lines in touched files); run project tests via its own manifest/CI command as baseline.
2. **Filter non-repo files:** run `node scripts/scope.mjs <files...> [--json]` from this skill's folder (`0` clean, `3` flagged, `2` usage/input error). Drop truly generated/vendored files (`linguist-*`/headers) and keep formatter/linter off-marker regions untouched.
3. **Verify project tools:** identify configured formatter/linter from configs, manifests, lockfiles, CI, and pre-commit; resolve via project toolchain (`npm exec`, `bun run`, `./node_modules/.bin/`, `uv run`, `poetry run`) and match `--version` against lockfile/manifest (stop tool fixes for mismatches or global-only binaries and report).
4. **Sample untracked conventions:** for naming case, import grouping/order, layout, export style, and error style, sample nearest neighbors (same folder first — folder consistency beats repo-wide). Dominant patterns win; split modules/folders or uncertainty count as two conventions (record counts/locations).
5. **Apply tool fixes:** run formatter then safe linter fixes on scope only (for diffs, check base via `git show <base>:<path>` first; if dirty, keep only hunks overlapping changed lines and leave prior drift). When asked to configure missing tools, pick ecosystem defaults matching step-4 patterns and apply to scope only.
6. **Apply hand fixes & Surface splits:** fix remaining lint/step-4 deviations in scope (rename local/private refs; propose public API/CLI/config/route/field renames with callers for approval; leave logic-requiring lints). Report split conventions with counts and affected lines as non-blocking questions.

## Rules & Verification
- Conventions come strictly from repo config or files (never outside taste). Stay strictly in scope; run project-pinned tool versions; preserve behavior and side-effecting import order; never silently resolve split conventions; skip generated/vendored/off-marker regions. Hand off dashes (`dedash`), middle dots (`dedot`), bloat/dead code (`debloat`); no-drift runs change nothing. Edit safely (assert target/MISS, UTF-8, preserve line endings, per-occurrence, script bulk moves).
- Confirm: project-resolved tools report scope clean (or reasons listed); tests match baseline; every diff hunk is in scope and style-only; splits carry counts and public renames wait for confirmation. Report changes per file/rule, splits, logic-blocked lints, proposed public renames, out-of-scope drift, version mismatches, and handoffs.
