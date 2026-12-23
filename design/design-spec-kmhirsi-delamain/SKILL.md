---
name: design-spec
description: Infer a repo's design spec (tokens, palette, scales, type, themes, contrast, parts, command line output) by script, grade its UI hygiene, and write a report with the failure points and next steps. Use when the user wants the UI section for a repo, to know how clean a repo's design is, or to start bringing any codebase (web, mobile, desktop, CLI) to one design system.
---

# Design spec

One command reads a whole repo and writes two files. Run it from the repo root of delamain:

```sh
node skills/design-spec/spec.mjs <repo> --out <dir>    # writes <dir>/design-spec.json and <dir>/DESIGN-REPORT.md
node skills/design-spec/spec.mjs <repo> --json         # prints the spec
node skills/design-spec/spec.mjs <repo> --strict       # exits 1 when the verdict is failing
```

The Web UI runs the same thing from the UI view of any repo that is not delamain (`POST /design-spec`), and `delamain design <repo>` runs it from the CLI. The UI view also writes the two files to `docs/design/` of the checkout (**Write the spec**, or **Update the spec** when the saved report no longer matches the code), the way the Codebase view writes its map. The reader leaves those two files out, so writing them does not change the next reading.

## What it reads

- **Surfaces.** Web (CSS, HTML, JSX/TSX, Vue, Svelte, Tailwind classes), Android XML and Compose, Swift and colorsets, XAML and C#, Python (Qt, Tk), Flutter, Go and Rust TUIs, design token JSON, and command line output (chalk and its kin, rich, click, colorama, termcolor, lipgloss, tput, raw escape codes).
- **Scope.** Docs, tests, fixtures, examples, mocks and vendored code are left out (`NOT_PRODUCT` in `spec.mjs`), and so is every `exclude` line in the repo's `ui-census.json`. The report gives the count left out.
- **Kind.** `visual`, `cli`, `mixed`, or no UI at all.

## How it grades

Each check scores 0 to 1 against a weight. The checks: the code can be read, tokens are declared, colours go through tokens, palette size and near-duplicates, lengths on a scale, copy-pasted rules, inline styles, themes, text contrast, font families. A command line tool has its own checks: NO_COLOR and pipes, raw escape codes, styles in one place, status symbols, output colours.

- **Gate.** When almost every colour is written by hand (colour use under `GATE`), or no tokens are declared, the grade is capped at 49 and the verdict is `failing`, whatever the rest scores. The report says which check capped it.
- **Verdicts.** `clean` (B or better), `needs-work`, `failing`, `unreadable`, `unstyled` (a UI on the toolkit's defaults, nothing to grade), `no-ui`.

## Reading the report

The report follows the sections of delamain's own UI view, in its order: Mark, Wordmark and lockups, Colour, Type, Space and shape, Components, Motion and sound, Words, Assets, Exceptions (`SECTIONS` in `sections.mjs`). It rebuilds every section it can from the code, and says plainly what it could not.

- **Banner.** The verdict, the grade, what fails with `file:line`, and the first next step.
- **Summary and Sections.** The kind, stacks and counts, then one row per section with its state: ✅ pass, 🟡 partial, ⚠️ warn, ❌ fail, ⬜ gap (nothing found), ➖ does not apply (type and space of a command line tool).
- **Each section.** What was found, as tables; its checks; its findings with `file:line`; and its gaps, each with where it looked and the next step.
- **Checks and Next steps.** The grade of each check, and the next steps with the score each one would gain.

## Rules

- Report the verdict and the banner's failure points to the owner as they are. A `failing` repo is said to fail, loudly.
- A suggestion of the form `→ use <token>` is a guess by colour distance. Check it before a mass replace.
- When a repo's grade looks wrong, find the reader or check that is wrong, fix it with a test in `spec.test.mjs`, and run the repo again. Never tune a threshold for one repo.
