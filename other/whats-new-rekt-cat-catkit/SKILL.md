---
name: whats-new
description: Checks what changed in Claude Code, its models and its token-saving features since the kit's notes were last verified, and proposes the kit changes that follow.
disable-model-invocation: true
argument-hint: "[topic]"
---

Request: $ARGUMENTS

Claude Code and its models change faster than this kit. The kit's notes on them are in
`${CLAUDE_PLUGIN_ROOT}/references/platform-facts.json`, with the date they were last checked and the pages they come from.
This command finds what is new since then. It reads and proposes; it changes nothing until the owner says yes.

## 1. Read

1. Read the facts file. Note `verified` and `sources`.
2. Read each page in `sources` with the web tools. For the release notes (`CHANGELOG.md` of Claude Code) read every entry newer
   than `verified`. Use only these pages and the official documentation. Never send project names, paths or personal details
   in a search or request.
3. In the kit's own repository, also read `docs/THIRD-PARTY.md`. For each outside plugin, compare its pinned commit with the
   repository's current default branch and read the commits since (`git ls-remote`, or the repository's commit list). A newer
   commit is a **maybe** row; one that fixes a security problem is a **should**. Moving a pin follows `Before moving a pin`
   there, starting with `/catkit:vet-extension`.
4. If a page cannot be read, say so and treat that area as not checked. Do not fill the gap from memory.

## 2. Compare

List what is new or changed in each area, with the page or release entry that says so:

- **Models:** new, renamed or retired models and aliases; changed defaults; the effort levels each model supports.
- **Helpers (agents):** new or removed frontmatter fields, changed effort or turn behaviour, changed rules for plugin agents.
- **Hooks and skills:** new events, new fields, changed behaviour, anything deprecated.
- **Cost and quality:** new ways to save tokens or raise output (caching, context handling, effort, planning or review
  features, settings). Say what each is, and whether it needs a paid plan or extra usage.
- **Breaking changes:** anything the kit's current files rely on (see `relies` in the facts file) that no longer holds.

Also run `node "${CLAUDE_PLUGIN_ROOT}/scripts/kit-check.mjs" --freshness` and `node scripts/check-kit.mjs` if this is the kit's own
repository, and include what they report.

## 3. Report

One table, most important first: **What changed · Where (page or release) · What it means for CatKit · Proposed change ·
Risk**. Mark each row **must** (the kit breaks or gives wrong advice), **should** (clear gain) or **maybe** (idea; say what
would show it is worth it, for example a benchmark run). Say plainly what you could not check. If nothing affects the
kit, say so and still offer to update the verified date.

## 4. Apply, only after a yes

Go through the rows the owner accepts, one at a time: read the files involved, show the exact change, apply it. In the kit's
own repository follow its rules (branch, tests, `CHANGELOG.md`, version, `docs/MODELS.md` for helper models). In another
project, only `/catkit:set-models` and the project's own files change; a change to the kit itself is a note for the kit's
owner. When the rows are done, set `verified` in the facts file to today's date and update the facts that changed. A new
model or setting that could cost more or change quality is proposed for a benchmark run first, never made a default
unmeasured.
