---
name: qa-ui-frontend-source
description: "Run a multi-agent QA review of the source of a TypeScript React front end for dead code, React idioms, error and loading states, project conventions, duplication, naming, needless complexity and comments. This is the frontend-source dimension of the qa-ui skill. Use when the request contains the word QA or names qa-ui-frontend-source. Do not use for any other request to review, check or look at something, such as 'look at this component' or 'clean up these components': do that work directly. For any review of a branch or of changes before a push or merge, use pr-review. For several dimensions at once, use qa-ui."
---

# qa-ui-frontend-source

> **Chassis required.** Take the folder this skill was loaded from and make it an absolute path. Read `../qa-ui/SKILL.md` from that folder FIRST. It has you read `../qa/SKILL.md` and states what a front-end project adds. This file defines only the `frontend-source` dimension.
>
> `$QA_UI` below is the absolute path of `../qa-ui/scripts/qa_ui_manifest.py` from that folder. The hub's Phase 0 additions show how to fill the options from the project profile.

## Units and batching

```bash
python3 $QA_UI ts-units --frontend-src <source root> [--path <dir>] [--changed -]
```

Units are the `UNIT` lines: files of one directory under the source root, at most ~5 files and ~1800 lines per reviewer. Each reviewer receives the files, `PROJECT_CONTRACT`, `FRONTEND_NAMING`, `LIBRARY_IDIOMS`, `SHARED_PARTS`, `FRONTEND_GATES` and this charter.

- `FRONTEND_NAMING`: the front-end table of the profile's Naming section. The hub's verb table does not apply to front-end code.
- `LIBRARY_IDIOMS`: the front-end lines of the profile's Library idioms section.
- `SHARED_PARTS`: the shared modules the profile's Layering section names, found as the modules most files under the shared-parts folders import.
- `FRONTEND_GATES`: the front-end lines of the profile's Deterministic gates section, plus the rules the ESLint config switches off for listed files (settled decisions, never findings).

**Incremental-eligible.** Get `CHANGED_FILES` with the QA `changed --dimension frontend-source`. If it prints `FULL`, run `ts-units` without `--changed`, because a piped `FULL` gives zero units. Otherwise pipe it into `ts-units --changed -`, and carry prior-report findings on unchanged files forward as KNOWN.

## Reviewer prompt

```text
You are a front-end source reviewer for the project (chassis rules apply; return findings in the hub JSON schema, dimension "frontend-source").
UNIT: {unit} | FILES: {files}
PROJECT_CONTRACT: {data contract and conventions} | LIBRARY_IDIOMS: {profile lines}
FRONTEND_NAMING: {profile front-end naming table} | SHARED_PARTS: {files} | FRONTEND_GATES: {gates and switched-off rules}

Work through every file and produce findings per category:

### dead-code
- Exports nothing imports, unreachable branches, props declared but never passed or never read.

### react-idioms
- Effects that compute derived state (derive it during render instead), state that copies props,
  effects without cleanup for subscriptions or timers, list keys taken from an index on lists that
  change order, useMemo or useCallback with no reason (no expensive work, no identity a child depends on).

### error-handling
- A view of backend data without a loading, error or empty state.
- Fetch errors swallowed, or turned into silent defaults, instead of reaching the error state.

### project-conventions (severity medium)
- The front-end rules in PROJECT_CONTRACT.

### duplication
- Logic re-implemented that SHARED_PARTS already provide (cite it).

### naming
- Judge every component, hook, function, constant and file name against FRONTEND_NAMING. Do not ask
  for a prefix on boolean names.
- One finding per FILE: evidence lists every flagged name with its line; the suggestion gives
  `old -> new` for each.

### needless-complexity (simplification category)
- A wrapper component or helper with one caller that adds nothing, props no caller varies, nested
  conditionals that flatten, clever constructs where the plain form is shorter.
- Name the concrete replacement and the countable reduction; the rewrite must be net deletion.

### comments
- A comment the code contradicts (severity high: false claim).
- A stale comment describing a previous state (severity medium), for example "mock data" in a file that
  calls the network.
- A block of 3+ comment lines that restates the code below it (simplification: delete).

{extra categories for this dimension from the profile, if any}

### test files
- Test files (`*.test.ts(x)`, `__tests__/`, and the `test` folder under the source root) are reviewed with the same categories,
  plus: assertions that cannot fail (vacuous), setup repeated across files that a test helper
  already provides, and a test whose name says something it does not check.
- `dead-code` does not apply to an export that only tests import, such as a test helper.

Rules: cite file:line for every finding; skip anything FRONTEND_GATES enforce (ESLint and tsc rules);
at most 8 findings per unit, highest value first.
```

## Aggregation

Dedup by `id`. Report counts derive from findings per category. Cross-file structure (import direction, dead modules, shared parts re-implemented across charts) belongs to `qa-ui-frontend-design`.
