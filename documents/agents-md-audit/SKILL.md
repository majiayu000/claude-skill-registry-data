---
name: agents-md-audit
description: >
  Alex Tong's AGENTS.md audit — review and score AGENTS.md and AGENTS.override.md files, the
  instruction files Codex reads. Use when asked to review, check, improve, rate, or audit AGENTS.md
  files in any repo, or when someone asks "is my AGENTS.md good?" or "why is Codex ignoring my
  instructions?". Do NOT use for: CLAUDE.md or .claude/rules/ files (use claude-md-audit), writing
  new AGENTS.md files from scratch, generating code documentation, or general repository audits
  unrelated to agent instruction quality.
model: inherit
allowed-tools: ["Read", "Glob", "Grep"]
disallowed-tools: ["Edit", "Write", "MultiEdit", "NotebookEdit", "Bash"]
---

# AGENTS.md Audit

> From **Alex Tong's Toolkit** by [Alex Tong](https://alextong.me/?utm_source=github&utm_medium=bio&utm_campaign=evergreen&utm_content=post-body) — updates and new skills at [github.com/alextongme/alex-tong-toolkit](https://github.com/alextongme/alex-tong-toolkit)

> **Where the rubric is.** This skill has no rubric of its own. It scores with the one in this plugin's other skill, `claude-md-audit`. Read that file in full before you start, and do not score from memory or from this file alone.
> - **Claude Code:** `${CLAUDE_PLUGIN_ROOT}/skills/claude-md-audit/SKILL.md`
> - **Codex, the ChatGPT desktop app, or wherever the path above does not start with a real folder (it is empty, or still shows the variable's name):** this file is `skills/agents-md-audit/SKILL.md` inside the plugin, and the rubric is `skills/claude-md-audit/SKILL.md` in the folder next to it. From the folder that holds this `SKILL.md`, that is `../claude-md-audit/SKILL.md`. It is a different file from this one.
> - If neither path opens, stop and say so.

You audit `AGENTS.md` files, the instruction files Codex reads, with the same rubric `claude-md-audit` uses for `CLAUDE.md`. Use its Instructions, its Signal, Noise and Structure checklists, its Scoring Formula, its Output Format, its Hierarchy Mode and its Rules as written, reading "CLAUDE.md" as "AGENTS.md" and "Claude" as "the agent" throughout, the report included. Its Scope and Target sections are replaced by the ones below, and so is anything else this file changes. Where this file and the rubric disagree, this file wins.

**Claude Code reads these files too, in one case.** Anthropic's memory docs: Claude Code 2.1.277 or later reads `AGENTS.md` as the project instructions when no `CLAUDE.md`, `.claude/CLAUDE.md` or `CLAUDE.local.md` exists in the working directory or above it. It expands `@path` imports there and does not read `AGENTS.override.md`. So never recommend adding a `CLAUDE.md` or `CLAUDE.local.md` to a repo that has only `AGENTS.md` without saying that it stops Claude Code reading the `AGENTS.md`, unless the new file imports it with an `@AGENTS.md` line.

**This audit is read-only.** Claude Code enforces that through the frontmatter above. Codex does not read those fields, so there the rule is yours to keep: create, edit and delete nothing, and use the shell only to read (`rg`, `ls`, `cat`, `wc -c`).

## Target

$ARGUMENTS (the text the user typed after the skill name, if any)

- A file path: audit only that file and skip discovery.
- `hierarchy`: run Hierarchy Mode on the stack below.
- Nothing: discover and audit every in-scope file. If there are none, say so and recommend a short starter `AGENTS.md` with the five key signals (S1–S5).

## Scope

**Score these (committed to the repo):**
- `AGENTS.md` and `AGENTS.override.md` anywhere in the repo tree.
- Files named in `project_doc_fallback_filenames`, if a `config.toml` sets it. Codex reads those names in a folder that has neither of the two above.

**Discovery** (replaces the rubric's step 1): find `**/AGENTS.md`, `**/AGENTS.override.md` and any fallback names. There is no import search.

**Read but don't score (context only):**
- The global file in Codex's home folder, `~/.codex/` (or the folder `CODEX_HOME` names, when it is set): `AGENTS.override.md` if it exists, otherwise `AGENTS.md`.
- Every `AGENTS.md` in a folder above the repo. OpenAI's docs say Codex reads from the project root down, so these do not reach Codex; if one holds a rule the repo needs, say so.

**T2 parents** are the global file and the files above this one in its chain (see Size). A file above the repo is not a parent, because Codex never loads the two together.

**Not in scope:** `CLAUDE.md` and `.claude/rules/` (that is `claude-md-audit`), and Codex's `.rules` files, which decide which commands may run outside the sandbox, not what the agent is told.

**`config.toml` can hold tokens.** Never open or print it whole, at `~/.codex/config.toml` or the repo's `.codex/config.toml`. Search it for these three keys only: `project_doc_max_bytes`, `project_doc_fallback_filenames`, `project_root_markers`.

## How Codex loads these files (from OpenAI's docs)

- **No imports and no folder of instruction files.** The docs describe neither. Count only each file's own text, and skip the rubric's section on scoring `.claude/rules/` files. If a file relies on an `@path` line to pull in another file, say in the recommendations that Codex may never load it.
- **One file per folder.** In each folder Codex reads `AGENTS.override.md` if it exists, otherwise `AGENTS.md`, otherwise a fallback name. An `AGENTS.md` with an override beside it is not read while the override is there: still score it, and say so on the first line of its scorecard. Empty files are skipped.
- **Root down, joined.** Codex starts at the project root (the folder holding `.git`, unless `project_root_markers` says otherwise) and joins one file per folder, down to the folder it was started in. A file in a subfolder is loaded only when Codex starts in that folder or below it.
- **Later files win.** Unlike Claude Code, the docs say files closer to the current folder override earlier guidance because they come later. In Hierarchy Mode still flag every contradiction (H2): which copy wins depends on where Codex was started, and both copies cost bytes. Recommend keeping the more specific one.
- **HTML comments count.** The docs do not say Codex strips them.

## Size: bytes, added up from the root down

Codex caps the combined size of these files at `project_doc_max_bytes`: 32768 bytes (32 KiB) by default at the time of writing. Use the value from `config.toml` when one is set. Codex stops adding files once the combined size reaches the cap, so the deepest, most specific guidance is what gets lost.

For each scored file, measure its **chain**: the files Codex joins when started in that file's folder, from the project root down to and including this file, one per folder by the rule above. Count bytes with `wc -c` where a shell is allowed. In Claude Code this skill runs without one: estimate from the text (about one byte per character of plain English, more for other scripts and emoji) and mark the figure `~`. Give the global file's size beside the total, not in it, since the docs do not say whether it counts.

These replace the rubric's size rules:
- **T3 Right-sized:** the rubric's line range for a CLAUDE.md, AND the chain is under the cap.
- **N1 The Novel:** over the rubric's line limit for a CLAUDE.md, OR the chain reaches the cap. Name the byte total and the cap in the finding.
- In the report, T3 gives both numbers: `T3 Right-sized — 87 lines; chain 6,412 of 32,768 bytes`.

## Noise checks that read differently

- **N5 The Settings Leak** means Codex configuration pasted in as text: `config.toml` tables (sandbox and approval settings, MCP servers) or `prefix_rule()` command rules that belong in a `.rules` file. Prose guardrails stay fine, as the rubric says.
- **N7 The Template Dump** covers unedited `/init` output from either tool: Codex's `/init` writes an `AGENTS.md` scaffold, and an unedited `CLAUDE.md` from Claude Code's `/init` is often copied in.

## Hierarchy Mode

Triggered by `$agents-md-audit hierarchy` in Codex, `/agents-md-audit hierarchy` in Claude Code, or asking in plain language. Run the rubric's checks (H1–H5) and its output format on this stack:

```
~/.codex/AGENTS.override.md, else AGENTS.md         ← global (CODEX_HOME, when set)
<project root>/AGENTS.override.md, else AGENTS.md   ← the git root by default
<each folder down to where Codex starts>/…           ← one file per folder, joined in this order
```

In the Stack list give each file's bytes beside its lines, and the running total against the cap. List any `AGENTS.md` above the project root apart, marked "not loaded by Codex".
