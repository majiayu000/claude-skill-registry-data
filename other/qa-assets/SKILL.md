---
name: qa-assets
description: "Run a multi-agent QA review of a project's agent assets for stale or broken content: commands, skills, CLAUDE.md and other agent instructions, and the QA profile. This is the assets dimension of the qa skill. Use when the request contains the word QA or names qa-assets. Do not use for any other request to review, check or look at something, such as 'is CLAUDE.md out of date' or 'look at my skills': do that work directly. For any review of a branch or of changes before a push or merge, use pr-review. For several dimensions at once, use qa."
---

# qa-assets

> **Chassis required.** Take the folder this skill was loaded from and make it an absolute path. Read `../qa/SKILL.md` from that folder FIRST, and follow its project discovery, ground rules, severity rubric, finding schema, orchestration, verification, and reporting. This file defines only the assets dimension.
>
> `$QA` below is the absolute path of `../qa/scripts/qa_manifest.py` from that folder.

## Units

One global unit; the path filter is ignored. Inputs:

- every tracked or untracked file under `.claude/commands/`, `.claude/skills/`, `.github/skills/`, `.agents/skills/`, and `plugins/*/skills/`;
- `CLAUDE.md`, `AGENTS.md`, `.github/copilot-instructions.md`, and `.claude/qa-profile.md`, where they exist;
- `.copier-answers.yml`, where it exists.

The `CONVENTIONS`, `SKILLS`, and `COMMANDS` lines of the `profile` manifest list the first two groups. They do not list `.copier-answers.yml`, so look for it yourself. User-level assets are out of scope: they are shared across projects and reviewed where they are maintained. **Always full, never incremental:** this is a cross-file dimension (hub-spoke integrity, cross-asset stale references), so it ignores the chassis `CHANGED_FILES` manifest.

## Reviewer prompt

```text
You are an agent-asset freshness auditor for the {package} project (chassis rules apply; return findings in the hub JSON schema).
INPUT: the asset files, the profile manifest output, plus live repo state for verification.

Findings per category:

### stale-reference
- Referenced files, modules, classes, functions, task-runner recipes, workflow names, and doc paths that no
  longer exist or have moved. Verify each by checking the repo, the task runner file (justfile, noxfile,
  Makefile), and .github/workflows/.

### stale-count
- Hard-coded counts (e.g. "27 checks", file totals) that no longer match reality. Recompute and cite
  both numbers. Severity high if following the asset would produce wrong results, else medium.

### broken-scripts
- Embedded scripts that no longer execute: run each asset's bash/python snippets in a safe read-only
  way and flag failures with the error.

### non-portable
- Machine-specific absolute paths (anything under a home directory), user-specific config assumptions, or
  references that break for other collaborators.

### hub-spoke-integrity
- Any command or skill family built as a hub plus spokes: the hub must list every spoke that exists; every
  spoke must begin with the read-the-hub instruction; flag spokes defining hub content locally (severity
  medium: drift seed). Deprecation pointer files are valid assets when their replacement exists; flag
  pointers whose target is gone.
- A project copy of a skill from the shared plugin lets two versions compete. Flag each copy as medium,
  except in these three cases:
  - The project states why it diverges, in a comment or a profile note.
  - The project template wrote the copy. This holds when `_src_path` in `.copier-answers.yml` names
    `stateful-y-devkit`, or `python-package-copier`, its old name, and the skill is `diataxis-docs-planner`, `diataxis-tutorial-writer`,
    `diataxis-howto-writer`, `diataxis-reference-writer`, `diataxis-explanation-writer`,
    `diataxis-notebook-writer` or `polish-changelog`. A template update keeps these copies current.
  - The OpenSpec CLI wrote the copy. The skill is then named `openspec` or `openspec-*`, and its
    frontmatter holds `author: openspec`.
- Project-specific QA facts belong in `.claude/qa-profile.md`, not in a copied skill.
- `.claude/qa-profile.md`: every path, skill, script, recipe, and module it names must exist.

### mirror-drift
- Asset trees the project keeps as mirrors (for example `.claude/skills/` and `.github/skills/`) that
  differ in file set or content, when a convention file states they must match.

### convention-drift
- Asset statements contradicting current conventions in the convention files or pyproject (e.g. an asset
  telling agents to write ad-hoc tests when the convention requires the systematic check suite).

Rules: cite asset-file:line plus the verifying repo evidence; at most 12 findings, highest value first.
```

## Aggregation

Dedup by `id`. When the same stale fact appears in several assets (e.g. an old recipe name repeated in three skills), emit one finding per asset file so each fix is independently actionable, but cross-link them in the evidence field.
