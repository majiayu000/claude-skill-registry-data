---
name: qa-ui-frontend-design
description: "Run a multi-agent QA review of the design of a TypeScript React front end for import direction between folders, cycles, dead modules, shared parts written again, consistent naming and consistent coding patterns. This is the frontend-design dimension of the qa-ui skill. Use when the request contains the word QA or names qa-ui-frontend-design. Do not use for any other request to review, check or look at something, such as 'is the component structure sensible' or 'where does this belong': do that work directly. For any review of a branch or of changes before a push or merge, use pr-review. For several dimensions at once, use qa-ui."
---

# qa-ui-frontend-design

> **Chassis required.** Take the folder this skill was loaded from and make it an absolute path. Read `../qa-ui/SKILL.md` from that folder FIRST. It has you read `../qa/SKILL.md` and states what a front-end project adds. This file defines only the `frontend-design` dimension.
>
> `$QA_UI` below is the absolute path of `../qa-ui/scripts/qa_ui_manifest.py` from that folder. The hub's Phase 0 additions show how to fill the options from the project profile.

## Phase 0 manifest: import graph (`TS_IMPORT_GRAPH`)

Run `ts-imports` as the hub's Phase 0 additions show. Test files (`*.test.ts(x)`, `__tests__/`, and the `test` folder under the source root) are left out of every block. Blocks: `EDGES` between first-level directories of the source root and its top-level files, `CYCLES` among runtime edges, `NEVER_IMPORTED` modules, and `UNRESOLVED` specifiers. A non-empty `UNRESOLVED` block means the manifest missed an import form: stop and report it, as the hub does for a failed manifest.

**Layering contract (`LAYERING`).** The front-end rules of the profile's Layering section. When the profile marks them as an unconfirmed default, every finding they produce says so.

## Phase 0 manifest: pattern inventory (`TS_PATTERN_INVENTORY`)

Run `ts-patterns` as the hub's Phase 0 additions show. Test files are left out, as in `ts-imports`, and so are declaration files (`*.d.ts`) and type-only imports. The output has the blocks of the QA `patterns` manifest. `MIXED` lists each concern the front end handles with more than one pattern. For each pattern it gives the number of modules and the number of sites, places in the code that use the pattern. It also lists every module that uses the pattern. `SINGLE` lists the concerns with one pattern, with the same fields. A pattern an ESLint rule can enforce carries `[lint-owned: <rule>]`.

## Deterministic findings (no reviewer, no verification)

Built by the main loop from `TS_IMPORT_GRAPH` and `LAYERING`:

- Every `EDGES` line that breaks a `LAYERING` rule is one finding: category `dependency-direction`, severity `medium`, `high` when both ends are in one `CYCLES` entry. `[type-only]` edges are tolerated.
- Every `CYCLES` entry that the profile does not list under "Intended cycles" is one finding: category `dependency-direction`, severity `medium`. The evidence lists the edges that close the cycle, with one importing file each (find it with `grep -rn "from \"\.\./<target>" frontend/src/<source>`).

## Units

**Always full, never incremental:** a cross-file dimension. The path argument is ignored.

1. **Shared parts** (one reviewer per `ts-units` unit under the profile's shared-parts folders). Each also receives `SHARED_PARTS`: the modules most files under those folders import, found by counting their relative import specifiers.
2. **Dead modules** (one reviewer): the `NEVER_IMPORTED` files, plus the routing module.
3. **Naming consistency** (one reviewer): the `export` lines of every file under the source root, plus `FRONTEND_NAMING`.
4. **Patterns** (one reviewer): `TS_PATTERN_INVENTORY`, `FRONTEND_PATTERN_RULES` and `PROJECT_CONTRACT`, which carries what the convention files state. Skip this unit when `MIXED` is `none` and neither the profile's Patterns section nor the convention files name a front-end pattern. Say so in the report.

## Reviewer prompts

```text
You are a front-end design reviewer for the project (chassis rules apply; return findings in the hub JSON schema, dimension "frontend-design").
UNIT: {unit} | FILES: {files} | TS_IMPORT_GRAPH: {manifest} | LAYERING: {profile rules, labelled as the default}
PROJECT_CONTRACT: {data contract and conventions} | SHARED_PARTS: {files} | FRONTEND_NAMING: {profile table}
TS_PATTERN_INVENTORY: {manifest} | FRONTEND_PATTERN_RULES: {hub rules with the profile's front-end lines}

Findings per category (only the categories of this unit):

### shared-part-reimplemented (shared-parts units)
- A component that rebuilds what SHARED_PARTS provide, in place of the wrapper or the theme's builders.
- Cite the shared function or component the code should use.

### dead-module (dead-modules unit)
- A NEVER_IMPORTED file that no route, lazy import or entry point reaches. Read the routing module
  before reporting a page.

### naming-consistency (naming unit)
- The same concept under two names across files (a type, a prop, a component), or one name for two
  concepts. One finding per concept, listing every site; the suggestion names the one form to keep.

### pattern-consistency (patterns unit)
- For each concern under MIXED, read every site of the patterns to move, and two or three sites of
  the kept pattern (the pattern that the order in FRONTEND_PATTERN_RULES keeps). When no pattern is
  kept, read the sites of every pattern.
- For each concern under SINGLE, compare its pattern with the pattern that the profile or the
  convention files name. When they differ, read its modules.
- For each concern that only FRONTEND_PATTERN_RULES names, read the files it names. When it names
  none, search the source root for the concern.
- Judge each concern by FRONTEND_PATTERN_RULES and write findings in the form it gives.

Rules: cite file:line; at most 6 findings per unit, highest value first.
```

## Aggregation

Dedup by `id`. The deterministic findings enter the report as confirmed and skip verification. Report counts derive from findings per category. Per-file naming belongs to `qa-ui-frontend-source`.
