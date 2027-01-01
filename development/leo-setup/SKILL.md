---
name: leo-setup
description: Use first in any repo without `.agents/leo.md`, or when project facts changed. Inspects the repo and writes the adapter every leo-* skill reads.
---

# Leo Setup

**Original.**

The skills ship the method; the repo supplies the facts. This skill writes them once in `.agents/leo.md`, so no skill guesses a command, branch, or path.

<!-- leo:subagent-model -->
**Subagent model.** Do the work yourself by default. Delegate when it pays: independent pieces that can run in parallel, a wide search or long read whose details you will not need again, or a run whose output would flood your context. Keep small work inline: one-file edits, git and gh commands, reading a diff, posting a comment. A delegated agent gets a whole coherent piece (build, check, report), not one step, because each fresh agent pays to rebuild context; hand it what it lacks, not context you already hold, and run standalone `leo-code-review` checks yourself or in a fork. Finished work still gets one independent check: the gauntlet's review, whose lanes on a full diff always run as subagents, and its final verify. A delegated agent uses `subagent-model` from `.agents/leo.md` when it is set; otherwise one tier below your own model in the same vendor family, or your own model when you are on the smallest tier or cannot name it.
<!-- /leo:subagent-model -->

## Inspect

Read; do not run. Independent reads may go to subagents.

Read `inspect.md` for what to look at and the field each file yields.

A value found in two places that disagree is a question, not a pick.

## Propose

Fill every template field from the inspection, and show this table before writing anything:

| Field | Value | Source file |
|---|---|---|

Ask one question at a time per field you cannot infer, each with a recommendation. Never guess a command: every skill repeats a wrong value. Leave a field blank when it does not apply.

Always ask, whatever the inspection found:

- **Risk areas.** Which parts of this system must never change without `leo-grilling`? Names only (e.g. tenancy, payments, outbound sends), never how they could be attacked.
- **Customer-facing globs.** Which paths change something a customer sees or receives: UI directories, public API routes, email, SMS, or PDF templates.

Also ask `specs-plans-tracked` (`yes` or `no`). Keep the default `login`: the agent never types passwords and asks the user to log in.

`unused-code`, `cycles` and `copies` are the project's own checks (unused exports, files and dependencies; import cycles; copied code). Fill them only from tools the repo already has; add no dependency. `gate` is the one local command that runs everything CI runs. `ci-runs-checks` is `yes` only when CI runs these commands, `no` when there is no CI or it skips them.

Do not run the proposed commands (`format` and `lint-fix` rewrite files, `dev` never exits). Confirm each resolves (the script exists in its manifest, or the binary is on `PATH`) and mark any that do not.

## Write

Create `.agents/leo.md` from the template below with the confirmed values. Keep the template's field names exactly.

It holds no vulnerability details, secrets, tokens, or environment values, and risk areas and vendors are names only. Leave out any value that looks like a credential.

## Ignore

- When `specs-plans-tracked: no`, append the `specs` and `plans` paths to `.gitignore`.
- Create `.agents/gauntlet/` with a self-ignoring `.gitignore`, so reports never reach a commit and nothing under `.git/` is written:

```bash
mkdir -p .agents/gauntlet
printf '*\n' > .agents/gauntlet/.gitignore
```

## Routing

The routing block makes the triggers always-on, since skills fire only when the agent picks them. Ask: "Add the leo routing block to AGENTS.md?" On yes:

- Create `AGENTS.md` at the repo root if it does not exist.
- Insert the block below, or replace the existing block between the markers on a rerun. Leave the rest of the file untouched.
- Claude Code reads `CLAUDE.md`, not `AGENTS.md`. If `CLAUDE.md` is missing, create it containing `@AGENTS.md`. If it exists and neither imports nor links `AGENTS.md`, append a line `@AGENTS.md`.

```markdown
<!-- leo:routing -->
## leo skills

Project facts live in `.agents/leo.md`. Use the matching leo-* skill whenever a row applies.

| Trigger | Skill |
|---|---|
| Any bug, regression, error, crash, failing test, or wrong, broken, or slow behavior: first, before reading or editing code | `leo-diagnosing-bugs` |
| How something works or why it was built this way, before changing it | `leo-explain` |
| Before a feature, behavior change, or UI | `leo-brainstorming` |
| A plan or decision touching a `Risk areas` entry | `leo-grilling` |
| Spec exists, multi-step work ahead | `leo-writing-plans` |
| Plan exists, execute it | `leo-executing-plans` |
| Writing or changing code | `leo-tdd` |
| Before opening a PR | `leo-gauntlet` |
| Before claiming done, fixed, or passing | `leo-trust-but-verify` |
| Wrapping up a branch | `leo-finishing-branch` |
| Writing a reply, PR description, commit message, doc, or code comment | `leo-writing` |
<!-- /leo:routing -->
```

## Rerun

When `.agents/leo.md` exists, it is the baseline. Run Inspect and Propose, show a diff against the proposed file, and ask before overwriting. Hand edits that inspection did not contradict stay.

## TypeScript standards

Read `typescript-standards.md` when `tsconfig.json` exists (at the root or in any workspace package), on every run, including a rerun with `standards-source` set. Nothing is written to `docs/standards/` before the user says yes, and a failed step stops and is reported.

## Verification skill

When `customer-facing` has entries and `verify-skill` is blank, offer to create one with `leo-verification-skill`, so agents drive the app the same way every time.

## Permissions for unattended runs

`leo-mode` runs unattended only when its limits live in permission settings. Read `permissions.md` and propose an allow and deny list from the resolved commands; write it only on the user's yes.

## Finish

Report the files written or changed (including `AGENTS.md` and `CLAUDE.md`), fields left blank and why, commands that did not resolve, and ignore entries added. Do not commit.

## Template

Write `.agents/leo.md` with exactly these headings and field names:

````markdown
# leo adapter

Project facts for leo-* skills. Written by `leo-setup`; edit freely. Leave a field blank when it does not apply.

## Commands
- install:
- test:
- lint:
- lint-fix:
- format:
- typecheck:
- typecheck-changed:
- build:
- dev:
- unused-code:
- cycles:
- copies:
- gate:
- ci-runs-checks: <yes | no>
- formatting-owner: <hook | command | none>

## Git
- base-branch:
- worktree-dir: .worktrees/

## Paths
- specs: .agents/specs/
- plans: .agents/plans/
- specs-plans-tracked: <yes | no>
- research: docs/research/
- domain-terms: CONTEXT.md
- adr-dir: docs/adr/

## Rules
- rules-files: AGENTS.md
- standards-router:
- standards-source:
- rule-id-convention:

## Issues
- tracker: <linear | github | jira | none>
- id-pattern:

## Risk areas
<!-- Names only, never vulnerability details. A change touching one requires leo-grilling. -->
-

## Stack
- data-layer:
- auth:
- vendors:
- frontend-runtime:
- mobile-runtime:
- bundle-budget-command:
- index-check-command:
- benchmark-command:

## Live check
- dev-url:
- login: ask the user to log in
- verify-skill:
- customer-facing:
  -

## Review lanes
<!-- leo-gauntlet runs Security and Performance only when a diff touches these globs, read from the base branch. A blank security-paths runs Security on every diff, inline only for a diff leo-gauntlet calls small. -->
- security-paths:
  -
- performance-paths:
  -

## Agents
- subagent-model:
````
