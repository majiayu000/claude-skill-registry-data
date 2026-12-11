---
name: review
description: Code review of a diff, a branch or a pull request to one standard - approve when the change makes the code health better, never when it makes it worse - by a fresh shark:reviewer agent, with proved Blockers, labelled Nits, one verdict, the owner in the loop, and a review that learns from the owner. Posts through the user's PR pointer (by hand, a CLI or a connector). Use when the user says review, code review, review this PR or look at this diff.
---

# Review

A review answers one question: does this change make the code health better? If yes, approve it, even if it is not
perfect. If it makes the code health worse, do not approve it, except in an emergency that the owner names. Everything
else in a review serves that answer.

The main session (the operator) runs the review with the owner. A `shark:reviewer` agent does the reading, with fresh
eyes: it did not write the change and did not see the session that wrote it. The owner makes the decisions that only
the owner can make, and each judgement of the owner makes the next review better.

```
owner ─► 0 scope + pointer ─► 1 intent (owner confirms) ─► 2 reviewer (fresh eyes) ─► 3 refuter ─► 4 gate
                                                                                                       │
owner ◄── 5 verdict, Blockers, Decisions ◄──────────────────────────────────────────────────────────────┘
  │  agree · downgrade · dismiss · answer
  ▼
6 calibration log ─► 7 post (PR pointer) ─► author replies ─► next round (changed files only)
```

## Project values

| Section of `AGENTS.md` (or `CLAUDE.md`) | Used for |
| --- | --- |
| `## Commands` › `test <paths>`, `gate:scoped <paths>` | Test bite, regressions, proof tests |
| `## Commands` › `analyze:*`, `arch:check`, and `## Quality budgets` | The code-health fact |
| `## Invariants`, `## Architecture rules` | Kinds that block; `shark:invariant-guard` |
| `## Docs layout` | The spec, the decisions log, the handoff file (a defect that is deferred goes to the Queue, any other finding to the Backlog) |
| `## Repositories` (a workspace) | One review for each repository that the change touches |
| `## Owner rules` | Posts, long checks |

The files of the user, in `.shark/local/` (not in git):

| File | Content |
| --- | --- |
| `pr.md` | The PR pointer: how this user reads and posts pull requests here ([references/pr-pointer.md](references/pr-pointer.md)) |
| `review-calibration.md` | The owner's judgements of past findings ([references/calibration.md](references/calibration.md)) |
| `reviews/` | The review files while the review is open (the default out folder of the pointer). Git ignores them; step 9 removes them when the review ends |

## 0. Scope and pointer

1. Run `node ${CLAUDE_PLUGIN_ROOT}/skills/review/scripts/pr-pointer.mjs resolve --repo <repository>` (add
   `--workspace <folder>` in a workspace). If it prints `"source": "default"` and the user named a pull request, set
   up the pointer first (references/pr-pointer.md › Set it up). If it lists the problem that `out` is not ignored by
   git, add `.shark/local/` to `.gitignore` before the review writes a file.
2. Find the scope. A pull request: `pr:view` and `pr:diff` (or `mcp:view`, `mcp:diff`), then the head in a worktree
   (`pr:checkout`, or `git fetch` and `git worktree add --detach`). A branch or the working tree: the commits since the
   main branch, plus the working tree. Default: the working tree plus the commits since the main branch.
3. Make the **review worktree** at the head with
   `node ${CLAUDE_PLUGIN_ROOT}/skills/review/scripts/review-tree.mjs create --root <repository> [--head <ref>] [--link .venv,node_modules]`.
   It prints the tree `path` and its `head` sha. It makes a new shared clone for each call, with the same branch
   names, and it only reads your `.git` folder (a read-only `.git` in a sandbox is fine). When the working tree
   has uncommitted work, it copies that work into the review worktree and makes one snapshot commit there, so that
   HEAD holds the change and the scripts read it as `<base>...HEAD`. Your own tree and branch do not change. For a
   pull request, give `--head <the fetched ref>`. The reviewer works only in the review worktree. The base of the
   brief is the merge-base sha: `git merge-base <main branch> <head>`. **If `create` fails, stop:** report its error
   line and the verdict "not reviewed". Never review the change in this session instead. `create` also copies the
   rows of this machine (`.shark/local/AGENTS.md`, `AGENTS.local.md`, `CLAUDE.local.md`) into the tree, and never the
   other files of `.shark/local/`. A submodule or a nested repository with uncommitted work is not copied: `create`
   prints a line "not reviewed: <path>" and lists it in `skipped`. Put each `skipped` path into the Coverage table
   as "not read" with that reason.
4. In a workspace, list the repositories that the change touches. Each gets its own review and its own pointer. A
   contract that two repositories share (an API, an event, a schema) gets one more finding row in each review if
   the two sides do not change together (`## Invariants` › contracts).

## 1. Intent: ask the owner once

Write what the change is for in one or two sentences, from the pull request text, the linked issue, the commit
messages, the spec IDs and the handoff file. Say also what it does not touch. Show it to the owner as a question with
the answer filled in:

> Intent: "Caps the discount at 50 % for each invoice, so that a bad import cannot zero an invoice. Does not change
> the rounding." Correct?

The owner answers yes, or corrects it. Do not wait when the owner is not there: the review goes on with
"Confirmed: not asked (<reason>)". An intent that the owner corrected is the strongest input of the review: a change
that does not match it is a Blocker of kind `intent`.

## 2. The reviewer: fresh eyes

Start `shark:reviewer` in review mode. The brief gives: the review worktree, the base (the merge-base sha, never a
branch name) and head shas, the intent and its Confirmed line, the review file path (the pointer's `out`, as an
absolute path in the user's repository, not in the review worktree), the round and the previous review file, the
calibration files (repository and workspace), and the timebox (20 min for up to 400 changed lines; more only with a
reason).

If the diff touches an item of `## Invariants`, start `shark:invariant-guard` on the same range at the same time, and
give its report to the reviewer when it arrives (`SendMessage`), or merge its findings into the review yourself.

### The model: start at the default, escalate on evidence

The reviewer agent runs on its default model. Start it on a stronger model (the Agent tool's `model`) only when one of
these is true, and say which one:

| Escalate when | Because |
| --- | --- |
| The diff touches money, permissions, tenant data, auth or a migration | A missed defect there is expensive |
| More than about 800 changed lines, or more than 3 modules, that cannot be split | One reader must hold more context |
| The refuter refuted a Blocker of this review, or the owner dismissed a Blocker of the last review as false | The first reader's judgement was weak here |
| The calibration log has an `upgrade` for a key that this diff touches | The owner sees something the default model missed |
| The owner asks | |

A second, cheaper pass is never a substitute for a proof. Escalation buys judgement, not evidence.

## 3. The refuter

When the review has one Blocker or more, start a second `shark:reviewer` in refute mode, with the review file and
the Blocker IDs only. It did not write the review. Mark each Blocker that it refutes as `refuted` (with its
evidence), and each one that it is unsure about as a Question. Skip this step only for a review with no Blocker.

## 4. The gate

Run `node ${CLAUDE_PLUGIN_ROOT}/skills/review/scripts/review-gate.mjs check <review file> --root <review worktree> --base <base>`.
Exit 0 is the condition to show the review to the owner. The gate refuses: an inferred Blocker, a Blocker of a kind
that cannot block, a failure stated as a guess, a verdict that the findings or the facts do not allow (also an approval on a Code health or Test bite fact that was
not verified, except "Approve with comments (trusted)"), more Nits than
the cap, a deferred finding with no queue item, and a changed file that Coverage does not list.

## 5. The owner reads the verdict first

Show, in this order, and nothing else:

1. **The verdict** and the one-line reason, in this form: "Verdict: Request changes. 1 proved Blocker (money
   rounding). Code health: same. Tests: bite." Add the line that the gate printed (`review-gate: passed.`).
2. **The Blockers**, each with `file:line`, the failure and the proof.
3. **The Decisions for the owner**, as numbered questions, each with the recommendation. You (not the reviewer)
   record each one in the decisions store, before you show it, with
   `node ${CLAUDE_PLUGIN_ROOT}/skills/handoff/scripts/decisions.mjs ask --scope review --question "<the decision>" --recommend "<the recommendation, and why>"`
   (add `--option` for each choice). Say its id. An intent that you take without the owner is recorded with
   `ask --default`. The board of shark-overdrive shows the open entries in its PROJECT block. When the owner answers,
   run `decisions.mjs answer <id> --answer "<the answer>"`, and then change the review file.
4. One line with the counts of the Questions, Nits, Optionals, FYIs and Keeps, and the review file path. The owner
   opens the file for the rest (`/shark-read <file>` in shark-overdrive; `c` on a section starts a reply).

The owner can answer each finding: **agree**, **downgrade** (to a label), **upgrade**, **dismiss** (wrong), or
**wontfix** (true, not worth it here), with a reason. Each answer changes the review file (the Status, or the label)
and makes one row in the calibration log (step 6).

## 6. Calibration: the review learns the owner

Record each judgement of the owner in `.shark/local/review-calibration.md` (references/calibration.md). In a
workspace, ask one time whether a judgement applies to all repositories; if yes, write it to the workspace file.

When a key has 3 or more rows with the same owner action and a reason, propose one line for the project file
(`## Invariants`, `## Architecture rules`, or the code style chapter). The owner approves the line, or not. The
calibration log is private memory; the project file is the shared rule, and the shared rule wins.

## 7. Post

Follow the pointer:

| `post` | You do |
| --- | --- |
| `never` | Give the file path. Nothing goes to the host. |
| `ask` | Show what will be posted (the verdict, the Blockers, the Questions, the counts, and the Nits as one list). Post after the owner says yes, with `pr:post` or `mcp:post`. Each time. |
| `auto` | Post a comment review when the gate passes. Never with the approval state unless the pointer has `approve: allow`. |

The post holds what the author needs to act. It never holds the calibration notes, the refuter's work or the Keys.
A command never merges, closes or pushes. If the post fails, keep the file and say so; do not retry more than once.

## 8. The next round: the author replies

Read the replies (`pr:comments` or `mcp:comments`, or the owner relays them) and the new head.

- **Pushback.** For each reply to a Blocker, first check whether the author is right: the author often knows the code
  better. If the reply holds, the finding is `withdrawn` with the reason, and the calibration log gets a row. If it
  does not hold, the reviewer answers the reply with the evidence, and shows that it understood the reply.
- **"I will fix it later."** A follow-up that is only a promise is not a plan. A finding is `deferred` only with a queue
  item (a `HANDOFF.md` item, an issue, a URL); new complexity that the change adds is fixed in this change.
- **New head.** Start the reviewer for round `n + 1` with the previous review file. It reviews the files that changed
  since the last round and the findings that are still open, and adds a line to the History section.

## 9. Clean up

- **After each round** (the owner has the verdict, and the post needs no tree), remove the review worktree:
  `node ${CLAUDE_PLUGIN_ROOT}/skills/review/scripts/review-tree.mjs remove <tree path> --root <repository>`. Give the absolute path that `create` printed:
  `remove` deletes only a folder that `create` made, and exits 2 with the reason for any other path. A next round
  makes a new tree. The review file stays: the next round reads it.
- **When the review ends** (the change is merged or closed, or the owner says the review is done), remove its review
  files (`<out>/<repository>-<pr or sha>-r*.md`). Record the calibration rows (step 6) first: they keep the review
  name, not the file.

## Rules

- The session that wrote the change does not review it. Always a `shark:reviewer` agent. When a step before the agent fails, the review stops with the error; this session never
  gives the verdict itself.
- A review is a file. The reply to the owner gives the verdict and the path, not the whole file.
- Never post, approve, merge or close on the host without the pointer and, for `ask`, the owner's yes.
- No praise and no summary of what the diff does. A Keep row says what to keep and why.
- A disagreement between the owner and the author that the review cannot settle goes into the Decisions table and
  into the decisions store (`.shark/decisions.jsonl`, written with `decisions.mjs ask`), with both positions. A change does not wait for ever on a disagreement: name who
  decides (`## Owner rules`).
