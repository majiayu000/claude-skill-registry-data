---
name: prep-publish
description: Carry the framework tree to a green, committed release candidate — scope the dirty tree with the owner, `bun run prep`, the CI loop, `fli done`, one commit graded in a worktree. Stops before `fli ws:pub`, which the owner runs. Use when asked to ship, prep a release, or get CI green to publish.
disable-model-invocation: true
---

# Prep publish

From a dirty shared tree to **one local commit that `fli ws:pub`'s CI gate will pass**. `ws:pub` grades the release sha in a checkout of it, never this tree (`packages/cli/commands/workspace/publish/_steps/01b-ci.md`), so a green working tree proves nothing while other sessions keep files dirty — that gap is `FJS-009`. The owner runs `ws:pub`, the bump and the push; this skill ends at the commit.

## 1. Scope — the owner rules before anything is rewritten

`git status --porcelain` and `fli ws:changed`. Group every dirty path by the plan or package it belongs to: an `IDEAS/*.md` or `PLAN.md` the diff advances, else its package directory. Name each group with one line on what it does, read from its diff. **Put the groups to the owner with AskUserQuestion, `multiSelect`, "which ship"** — up to four groups per question; past sixteen, list them in text and ask which stay out. A group the owner leaves out is left exactly as found — unstaged and unedited, with no stash or restore — since another session is likely mid-way through it.

## 2. Prep, then read what it moved

`bun run prep` (snapshots and lint autofixes; `-- --full` also lowers typecheck baselines, worth it before a release). Then `git diff --stat` against what step 1 saw. **Every snapshot that moved gets one sentence: which in-scope change moved it.** A snapshot no in-scope change explains was moved by an out-of-scope group — leave it unstaged, and say so in the report.

## 3. The fast loop

`bun run ci:fast`, then read `.cache/ci-last.txt` — stdout carries headers only. Rerun one phase with `bun run ci -- --phase <name>` while fixing it, and the whole fast tier once at the end. **After every fix, `bun run prep` again before the next CI run**: a fix moves snapshots and lint as often as the change did, and each newly moved snapshot gets step 2's sentence. Each failure is one of three kinds:

| Kind | Examples | Action |
| --- | --- | --- |
| Mechanical | lint, a snapshot an in-scope change explains, a baseline that went down | fix and go on |
| A defect in scope | a suite, `structure`, `registers`, a raised typecheck baseline | fix at the owner with a red test first, as `fix-next` § 3–5 does; a fix that needs a ruling stops the run (`decision-rules`) |
| Not this release's | a failure inside an out-of-scope group, or one that reads as the machine (port, timing, stale process) | `fli find`, then `fli file`; it does not block the commit unless the owner says so |

**A new entry in `scripts/ci-allowances.json`, a test turned `test.failing`, and a raised timeout each go to the owner first** — they turn red green without fixing anything, which is the failure this skill exists to prevent.

## 4. Done, then commit

`fli done`, clearing what it lists for in-scope files; an item from an out-of-scope group gets one sentence. Stage the in-scope paths **by name** and commit. The message names each group and what it does, one line each, plus the attribution trailer — the owner reads it at `ws:pub` time to pick the bump.

## 5. Grade the commit, not the tree

The full tier against the commit, in a worktree beside the checkout as the pre-push hook builds one:

```sh
git worktree add --detach ../frontierjs-prep-publish HEAD
cd ../frontierjs-prep-publish && bun install --frozen-lockfile && bun run ci
```

Run it with `run_in_background` — about 50 minutes. Read that worktree's `.cache/ci-last.txt`. A red phase goes back through step 3's table in the main checkout, `prep` included; commit the fix on top (never amend, since another session may have committed), `git -C ../frontierjs-prep-publish checkout --detach <new sha>`, and rerun just the failed phases with `--phase`, then the full tier once.

**When green, hand the run to the gate, then remove the worktree:**

```sh
mkdir -p .cache/ci-runs && cp ../frontierjs-prep-publish/.cache/ci-runs/*.jsonl .cache/ci-runs/
git worktree remove ../frontierjs-prep-publish
```

`ws:pub` reads that run (`FJS-D2460`): its bump commit sits on this one, so the gate runs the fast tier — about 6 minutes — instead of the full one. A commit landing on top before `ws:pub` breaks the match, and the gate runs the full tier again.

## 6. Report

- The commit sha and its groups; `fli ws:changed` — the packages `ws:pub` will bump.
- Every snapshot step 2 explained, and every one it left unstaged.
- Each `FJS-###` filed, and anything the owner must rule on.
- The groups left out, so the next `/prep-publish` asks about them again.

Then a "What you need to do" list: `fli ws:pub <bump>`, with the bump this run recommends and why, run before anything else is committed.
