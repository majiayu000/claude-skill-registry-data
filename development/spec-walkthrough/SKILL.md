---
name: spec-walkthrough
description: >
  Write a short reading guide for the person who will review and approve a finished change: what
  to read first and why, which code delivers each requirement, what verify and review already
  proved (with links), and what still needs human eyes. Built only from the spec's saved files and
  git, never from memory of building the change. Use after spec-checkpoint, before or after
  spec-ship, when the user says "walk me through this change", "how should I review this PR",
  "reviewer guide", "where do I start reading this branch", or "/spec-walkthrough". Works on any
  branch, commit range or pull request, with or without a spec, in any language. Does not hunt
  for bugs (that is spec-review) and never posts to a PR or chat without a yes on the exact text.
license: MIT
---

# Walkthrough

An agent writes a change in one pass, so the pull request arrives with every area touched at once
and no order to read it in. This skill writes a reading guide for the **human** reviewer: where to
start, what to look at hardest, what the pipeline already proved, and what it could not settle.
It is not a review. It finds no bugs and ranks no code; `spec-review` does that.

```
investigate → create → approve → implement → verify → review → checkpoint → (walkthrough) → ship
```

## Project config (read first)

Load `.spec-driven.yml`: walk up from the current directory to the home folder, and the first one
found wins (a `multi-repo` config only applies inside the repos it lists). If none is found, check
`~/.spec-driven/workspaces.json`, which maps each multi-repo config to its repo paths. Use the
config whose repos contain the current directory. Its values beat anything you would detect or
assume. If `{specs_dir}/team.yml` exists, it holds the team's shared rules: read it first, and let
`.spec-driven.yml` override it. This skill uses `git` (base branch, PR target), `risk.enabled`,
`layout`/`repos`, and `specs_dir`.

**Multi-repo:** write one guide covering every listed repo with changes on this branch, grouped
by repo, with one **Change:** line per repo and Step 7 run per repo. **No config?** Work from the repo itself and say what you assumed.

## The one rule: sourced, not remembered

The agent that built the change is the one writing this guide, so memory is not a source. Build
the guide only from:

- the diff, `git log` and `git diff --stat` output;
- `requirements.md`, `verification-report.md` and `review.md`;
- the last ~20 lines of `log.md`, plus its `models:` and deviation lines;
- risk scores.

Every line names its source: `path:line`, a `verification-report.md` row, a `review.md` finding
number, or a `log.md` date. If an artefact is missing, say so ("no verification report: nothing
below was run") and do not fill the gap.

## Step 1: Work out what to describe

| User gave | Diff to describe | Spec |
|---|---|---|
| nothing, on a spec's branch | `git diff <merge-base with pr_target>...HEAD`, plus uncommitted changes (the **Change:** line then ends `+ uncommitted`) | `{specs_dir}/{feature}/` matched by branch or ticket |
| PR number or URL | `gh pr diff <n>` and `gh pr view <n>` | the PR's linked spec, if any |
| branch, commit range, or paths | that diff | none, unless one matches |

A PR given by number, while the current branch is not the PR's head branch (`gh pr view <n> --json
headRefName`): build the guide from `gh pr diff <n>` only. Skip the spec-folder writes and Step 7's
file lists, and say so in the guide.

No spec? Say "no spec: built from the diff and git only" in the guide. Skip the requirement map
and "Checked by the pipeline". Everything else still works. Without `gh`, fall back to a branch or
commit range.

## Step 2: Load cheaply

1. `git diff --stat` and `git diff --name-status` first (A/M/D/R). Open full hunks only to place
   a requirement or classify a file.
2. The README's **Resume here** block, then the artefacts listed above.
3. When `risk.enabled` is on and `{specs_dir}/context/risk.md` exists, run
   `spec-driven-dev risk --files=<changed files> --json` (or
   `npx -y @benjaminthomas/spec-driven-dev risk …`). When risk is off, skip this and never
   mention it.

## Step 3: Classify each changed file

Sort every changed file into the first group that fits, in this order. Highest stakes first.

1. **Deletions:** deleted files, large removed blocks, removed or skipped tests, loosened
   assertions. A test file that removes, skips or loosens a test goes here, even if it also adds
   tests. Skip markers are skip, only, xfail, ignore, disabled or similar in any language. Loosened
   means fewer or weaker assertions, such as a truthiness-only check.
2. **Data:** schema, migrations, persisted formats, data backfills, irreversible writes or deletes.
3. **Trust boundaries:** auth, permissions, tenant isolation, secrets, payments, personal data,
   parsing untrusted input.
4. **High and critical risk files** (only when risk is on): add the score.
5. **Config, CI, build, infra and dependency manifests.**
6. **Main logic:** pick the one path a user or caller follows end to end and list its files in
   call order.
7. **Tests.**
8. **Skim:** generated files, lockfiles, snapshots, pure formatting or renames, and docs
   (README, changelogs, guides). If the docs or prompts are the product itself, they belong with
   the main logic (group 6) instead.

Detect each group from the repo's own layout and names: its test folders and file patterns, its
migration folder, its manifest and CI files. Do not assume one language's conventions.

Write each item as one line: `n. path (+a/−d) — why it's here; what to check`. Keep the tone
factual ("why it's here; what to check"), not a judgement of quality. Use at most ~15 numbered
items. Group the rest in one line, such as "9 test files — skim, list in review.md".

## Step 4: Requirement map (spec only)

A table `Req | Delivered by | Verify | Review`, one row per requirement R1…:

- **Delivered by:** the `path:line` from review.md's Requirements table, or from the diff when
  review.md is missing.
- **Verify:** the verdict and a link to the evidence in `verification-report.md`.
- **Review:** the finding number, if any.

Mark ❌ for a requirement with no code, and mark FAIL and SKIPPED verdicts as they are.

## Step 5: Needs human eyes

One list of what the pipeline did not settle. Leave out any bullet that is empty:

- changed behaviour with no test: check each new or changed function, method, route or branch, not
  each file. Search the repo's tests for its name (for example `git grep -n <name> -- <test paths>`).
  If no test calls it, list it;
- tests deleted, skipped (skip, only, xfail, ignore or similar markers in any language), or with
  fewer or looser assertions;
- scope added: changed files that no task's Files to Create/Modify lists (spec only); **Quick-lane specs** (no `tasks/` folder): use `requirements.md`'s **Files** list.
- criteria that are SKIPPED or not covered by verify;
- review.md findings with `Status: open` or `accepted by …`;
- every group 2 and group 3 file, named again here.

Each bullet names its source.

## Step 6: Checked by the pipeline (spec only)

At most 6 bullets of what verify and review checked, each with its evidence link, under the
heading "Checked by the pipeline (spot-check one)". Include the lint, typecheck and test line from
review.md's **Checks**. This lets the reviewer choose to trust the pipeline instead of redoing it,
and spot-check one item to confirm.

## Step 7: Stale evidence

With no spec, do only item 1 and leave out the "Changed since" section: there is no verify or
review evidence to go stale.

1. Take the head of the change you describe: `HEAD`, or the end of the range or PR the user gave.
   Record its short sha on the guide's **Change:** line, with the run date as `YYYY-MM-DD`.
2. Find the commit review ran on: the sha after `...` on review.md's **Reviewed:** line, or the commit
   the report says it ran on ("at …", "on top of …"). Find the commit verify ran on the same way, from
   verification-report.md or its `spec-verify` line in `log.md`. If several shas fit, name the one used
   in the guide. A missing report is said, not guessed: "no review.md: no review commit to
   compare".
3. If a named commit is older than that head, list `git diff --name-only <that sha>..<head>` under
   "Changed since verify/review", and say the evidence does not cover those files.
4. If no sha is named, say "<verify|review> commit unknown; its evidence may not cover commits
   after <the report's date>". Then list `git log --oneline --since=<date>` within the change.

## Step 8: Write and report

Use `references/walkthrough-template.md`.

- **With a spec:** write `{specs_dir}/{feature}/walkthrough.md`, overwriting an older one. Append
  one line to `log.md`: `<YYYY-MM-DD> spec-walkthrough · Guide for <sha>: N reading items, H need human
  eyes` (the run date). In the README's **Resume here**, leave Stage and Next alone and add or replace
  one line as the last line of the block: `- **Walkthrough:** walkthrough.md for <sha>`.
- **Without a spec:** show the guide in chat. Write a file only if the user asks.

If a PR exists for the branch (`gh pr view` succeeds, or the user gave a PR), ask: "Post this as a
PR comment? (shows the exact text first)". Show the exact text, and post it with
`gh pr comment <n> --body-file -`, with the text on stdin so no file is written, only after a yes. With no PR, do not offer.

With a spec, also tell the user that `spec-ship` adds a short form (the first reading items and
"Needs human eyes") to the PR body.

## Size

The guide fits about one screen: at most ~80 lines, no pasted code, links instead of quotes, and
at most ~15 reading items.

## Boundaries

- Writes only `walkthrough.md`, one `log.md` line and the **Walkthrough** line in **Resume here**.
- Never edits code, commits or pushes, and never changes `review.md`.
- Never relabels, softens or hides a finding. Open findings stay open in the guide.
- Never posts to a PR, issue or chat without the user's yes on the exact text.
