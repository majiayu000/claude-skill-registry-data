---
name: comment-hygiene
version: 0.3.3
description: Audit and trim overlong comments and docstrings in Go, Python and TypeScript - single-line walls, long runs, block comments and docstrings that became design docs. Use when comments grew into essays, before a review, or when asked to audit comment length or clean up noisy documentation.
---

# Comment Hygiene

Comments are a maintenance cost. This skill finds the ones that stopped paying for themselves and
proposes a fix. It is an audit first: it reports, then a separate approved pass edits.

The thresholds in this file are defaults. Override them in the command, not by editing the skill.

## 1. When to invoke

- "These comments are too long", "audit the comments", "trim the docs in code".
- Before a review or a release, as a cheap readability pass.
- After generated or copied code lands, to separate real comments from noise.

Not for prose in markdown ([unslop](../../meta/unslop/SKILL.md)), not for expression cleanup
([logic-cleaner](../../refactoring/logic-cleaner/SKILL.md)), not for dead code
([codebase-hygiene-reviewer](../codebase-hygiene-reviewer/SKILL.md)).

## 2. What counts as too long

| Kind | Warning | Severe | Move to `docs/` (never a contract) |
|---|---|---|---|
| Single line (`//`, `#`) | text > 100 chars | > 160 chars | never |
| Run of line comments | >= 4 consecutive lines | >= 8 lines | > 2000 chars or >= 30 lines |
| Block (`/* ... */`) | >= 4 lines or > 240 chars | >= 10 lines or > 800 chars | > 2000 chars or >= 30 lines |
| Python docstring | >= 4 lines or > 240 chars | >= 10 lines or > 800 chars | > 2000 chars or >= 30 lines |

Length is a signal, not a verdict. A 40-line package doc comment that explains a state machine is
fine. A 6-line comment above `i++` is not. Read the preview before reporting a finding.

## 3. Comment kinds

- **Line comment.** `//` in Go and TypeScript, `#` in Python, above or after code.
- **Run.** Consecutive line comments with no blank line between them. Go doc comments and license
  headers both look like this, so classify by content, not by length alone.
- **Block.** `/* ... */` in Go and TypeScript. In Go these are usually package or file headers.
- **Docstring.** A triple-quoted string that opens a module, class or function body. It is Python's
  doc comment, so it is in scope; a triple-quoted string assigned to a variable is data, not a
  docstring, and is not in scope.

## 4. Always exclude

- **Directives.** `//go:build`, `//go:generate`, `//nolint`, `//lint:`, `//line`, `//export`,
  `# noqa`, `# type:`, `# pyright:`, `# pylint:`, `# fmt:`, `# ruff:`, `#!`, `// @ts-`, `// eslint-`,
  `// prettier-`, `/// <reference`, `//#region`. Removing or rewrapping these breaks builds.
- **License and copyright headers.** Keep them verbatim. SPDX identifiers too.
- **Generated code.** `*.gen.go`, `*.pb.go`, `*_pb2.py`, `*.d.ts`, `gen/`, `generated/`, `dist/`,
  `build/`, `vendor/`, `third-party/`.
- **Vendored and cached trees.** `node_modules`, `.venv`, `site-packages`, `.cache`, `.wt`.
- **Code examples inside a comment.** Fenced blocks, config snippets and `$` command lines are
  documentation. Long is expected; do not rewrap them.

## 5. Fix rules

1. A comment explains **why**. If it narrates **what** the next lines do, delete it or rename the
   symbol so the code says it.
2. One sentence per idea. A run of 8 lines that is one sentence gets reflowed, not deleted.
3. A `move` finding is a document, not a comment: extract the body to `docs/<topic>.md` (or an ADR
   for a decision), keep the exported symbol's first line and its contract, and leave a pointer such
   as `// Design: docs/state-machine.md`. Do not condense a `move` in place; it grows back. `warn` and
   `severe` findings are condensed in place.
4. Never move a contract. `Args`/`Returns`/`Raises`, a Go package doc's invariants, and any docstring
   a tool prints (`argparse(description=__doc__)`, a CLI's `--help`) stay at the call site. Move the
   rationale around them, not the contract. Check the caller before moving a module docstring.
4. Do not break a doc comment into a ladder of 3-word lines to fit a width. Reflow to the project's
   width (Go: 100, Python: 88 or 100, TypeScript: 100 or 120).
5. Keep the exported-symbol contract: Go doc comments start with the name, Python docstrings keep
   the PEP 257 summary line, TypeScript JSDoc keeps `@param` and `@returns`.
6. Never edit inside a license header, a directive, or a fenced example.
7. If the comment documents a decision that is still true, leave it. Length alone is not a reason to
   delete context the next reader cannot recover from git history.

## 6. Workflow

1. **Scope.** Audit tracked files (`git ls-files`). The script's `--tracked-only` does this.
2. **Scan.** `python3 scripts/audit_comments.py --root . --tracked-only --format md`. For TypeScript,
   `node scripts/audit_comments_ts.mjs --root . --format md` (needs `typescript` resolvable).
3. **Adopt a baseline in a repo with existing debt.** Write the current findings once
   (`--write-baseline .rsk/comment-baseline.txt --baseline-min severe`), commit the file, and gate
   CI with `--baseline`: only new comments fail. `--baseline-min` keeps warnings out of the file. Fingerprints ignore line numbers, so edits above a comment do not
   resurrect it, and a reworded comment is a new finding on purpose.
3. **Triage.** Drop directives, license headers, generated code and fenced examples. The script
   already filters most of them; confirm the rest by reading the preview.
4. **Group.** Per file, then per symbol. Three long comments in one function is one finding.
5. **Report** to the OS temp dir, never into the repo unless asked. Rank severe first.
6. **Fix** only after approval, one file per change, tests green between files. Re-run the scan and
   report the delta.

Report shape:

```
## <repo>
| severity | lang | kind | lines | chars | location | preview |
|---|---|---|---|---|---|---|
| severe | go | run | 1-141 | 9532 | internal/adapter.go:1 | Package ... |
```

## 7. Language notes

- **Go.** Package doc comments are allowed to be long; a design essay inside one is a `docs/` page
  wearing a comment's clothes. Separate a multi-paragraph doc comment from the license header: the
  license stays, the essay moves.
- **Python.** Docstrings are the doc channel; a module docstring over 40 lines is a README. Inline
  `#` runs above code are the usual offenders because Python has no other line-comment form.
- **TypeScript.** `//` runs are not API docs. JSDoc belongs on exported declarations only. In
  `.tsx`, a Python-style scanner sees JSX text as code; the Node script parses instead, so prefer it
  for React files.

## 8. Tests

`tests/run.sh` runs the Python scanner's unit tests and the TypeScript fixture when `typescript` is
resolvable. The fixtures pin the false positives that matter: Go build tags and raw strings, Python
shebangs, coding cookies and `noqa`, JSX text and `biome-ignore`, and the 2000-char line between a
`severe` and a `move`.

## 9. Tooling

Native linters catch line width but not comment shape. Wire one as a cheap secondary gate:
`golangci-lint` (`lll`, `godot`), `ruff` (`E501`, `pydocstyle`), ESLint (`max-len`,
`eslint-plugin-jsdoc`). The script in this skill is the primary gate because it understands runs,
blocks and docstrings and separates them from directives and licenses. Commands and CI wiring are in
[RECIPES.md](RECIPES.md).
