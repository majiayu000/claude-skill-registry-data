---
name: issue-fold
user-invocable: true
version: 5.0.3
argument-hint: "[--dry-run] [--apply]"
author: "Gabriel Trabanco <1969593+gtrabanco@users.noreply.github.com>"
license: MIT
description: >
  Issue-reduction pass over a project's forge or local backlog (GitHub, GitLab,
  Gitea/Forgejo, local Markdown): classify open issues into fixed verdicts,
  fold same-surface families into one bounded umbrella, close verified-fixed
  bugs with evidence, and preview every mutation before applying it. Triggers:
  "issue-fold", "reduce the issues", "combine the issues", "fold the backlog".
---

# issue-fold — forge-agnostic issue-reduction pass

Default mode is **`--dry-run`**: read, normalize, judge, and print the proposed
consolidation table plus the exact commands. Nothing mutates until the owner
confirms and `--apply` runs. Provider detection and the guarded read reuse the
runner's forge layer (`runner forge-read`); never re-implement a parallel adapter.

## Turn contract

Load and verify the canonical
[Turn contract](../orchestration-envelope/references/TURN_CONTRACT.md). The
default is the **read-only profile**; only an owner-confirmed `--apply` enables a
write box. Skill-specific additions:

```
✓ Provider detected from `git remote -v` or project config (`AGENTIC_WORKFLOW_FORGE` / `--forge`); never assume `gh`
✓ `--dry-run` is the default: every mutation is previewed, none executed without explicit owner confirmation
✓ In-flight work is immutable: an issue with a live branch, active worktree, or open PR is never folded, edited, or closed
✓ Every closure cites a reproduction check run in this session (command + observed output at head)
✓ Every applied mutation preserves bidirectional links and is followed by `runner docs-generate --check` PASS
```

Missing reference → STOP. About to end the turn with any box unchecked? The
turn is NOT done — complete the missing box first.

## When to use

- The owner asks to reduce, combine, or clean the open backlog.
- Before planning a wave: fold same-surface families first to cut session cost.
- After a triage batch, to sweep duplicates and no-longer-reproducing bugs.

## Step 0 — Detect forge and read the backlog (always first)

1. **Detect the provider** from `git remote -v` and project config
   (`AGENTIC_WORKFLOW_FORGE` / `--forge`); never hardcode `gh`.
2. **Read the open set and in-flight state** with the detected surface:

   | Provider | List / read | Mutate |
   |---|---|---|
   | GitHub (`gh`) | `gh issue list --state open --limit 200 --json number,title,labels,state` · body `runner forge-read issue <N> --comments` · `gh pr list --state open` | `gh issue comment`, `gh issue edit`, `gh issue close` |
   | GitLab (`glab`) | `glab issue list` · `glab issue view <N>` · `glab mr list` | `glab issue note`, `glab issue update`, `glab issue close` |
   | Gitea/Forgejo (`tea`, or `gt` when detected) | `tea issues list` · `tea issues <N>` · `tea pulls list` | `tea issues comment`, `tea issues close` |
   | Local / no CLI | local Markdown backlog files, `docs/ROADMAP.md` both tables | edit local files after consent |

3. **In-flight evidence**: open PR, live `git branch`, active `git worktree list`
   entry, or roadmap row `in-progress` ⇒ `inFlight: true`.
4. **Normalize every issue** to the common record before analyzing:
   `id · title · body · labels · surfaces · inFlight · state`. Read `surfaces`
   from the body's `## Surfaces` declaration (or `runner batch-scheduler
   --infer-surfaces <N>` when absent); never hand-guess a lane.
5. Print the normalized set compactly before judging anything.

## The four verdicts

Judge every open issue into exactly one verdict, evidence recorded per issue:

1. **In-progress / excluded** — `inFlight: true`, owner-excluded, or roadmap
   `in-progress`. Never touched this pass.
2. **Blocked** — native `blocked-by` (authoritative) or prose `## Dependencies`
   points at an open issue or parked gate. Report only.
3. **Fixed-on-tree** — the defect does not reproduce at head: verify the actual
   file, line, and command; on confirmation → Close step.
4. **Foldable** — another open issue shares its module, files, or verified root
   cause: a family, not an identical duplicate. → Fold step.

A same-report duplicate closes one side as duplicate-of-the-other, keeping the
better report.

## Grouping and cut rules (deterministic)

Apply every rule before proposing a fold; one failure ⇒ no fold:

- **Surface cohesion** — group only issues sharing a module, file set, or root
  cause verified in code; same wording is not cohesion.
- **Scope ceiling** — a consolidated group above a bounded fix (more than 3–4
  files or multiple layers) is not one flat fix: promote it to a Feature via
  `/unit-lane --from-issue <N>` with a phased `SPEC.md`.
- **Urgency separation** — never mix critical fixes (`urgent` / `fix-now`) with
  cosmetic or low-priority debt in one group.
- **Relations already exist** — the issues reference each other in body, roadmap
  dependency cell, or a family comment; inventing a relation is manufacturing
  scope.
- **Same tier, honest size** — `postponed` / `blocked` issues stay out unless
  named as an explicit out-of-scope slice; the union stays executor-sized.
- **Nothing is lost** — each origin issue's acceptance criteria, reproduction
  steps, and links are preserved verbatim in the umbrella.

## Preview and consent (`open-questions@1`)

`--dry-run` prints this table and the exact mutation commands, then stops:

```
Issue Madre ← Issues Absorbidas | Cohesion reason | Combined surfaces | Commands
```

End the preview with an `open-questions@1` consent block: one row per fold or
close asking for an explicit yes/no (`runner needs-input` prints the canonical
block; paste it verbatim and stop). Run mutations only after the owner confirms
and passes `--apply`. Never apply a fold or close the preview did not list.

## Close step — fixed-on-tree (apply)

1. Re-verify the defect on the tree; paste the file/line state and observed
   command output into the closing comment.
2. Close with evidence using the detected provider (`gh issue close <n>
   --reason completed`, `glab issue close <n>`, `tea issues close <n>`, or the
   local file edit).
3. Update a `docs/ROADMAP.md` `## Fixes` row to `done` in the same session and
   run `runner docs-generate --check` to PASS.

## Fold step — foldable family (apply)

1. Create the umbrella on the detected provider (or local backlog):
   - title: `feat(<area>): <family-name> fold — folds #a #b #c`;
   - body: `## What`, one slice per origin issue quoting its acceptance criteria,
     reproduction steps, and links verbatim, the landing order,
     `## Out of scope`, and the `## Surfaces` block.
2. For each origin issue, before closing it: comment the mother issue link and
   the slice number, apply the `duplicate` or `consolidated` label, then close
   not-planned with the traceability comment (or its local equivalent).
3. Update `docs/ROADMAP.md` in the same session: origin rows
   `folded → <NNN>` and the umbrella row with its summary; run
   `runner docs-generate --check` to PASS.

## Guardrails

Allowed: read issues/PRs/roadmap/tree; print previews and exact commands;
mutate only after explicit confirmation and `--apply`; create one umbrella per
family; update roadmap rows in the same session.

Forbidden: mutating the tracker in `--dry-run`; touching `inFlight` issues;
manufacturing a relation; folding across urgency or tier; closing without a
reproduction attempt; silently editing an origin body; starting implementation
of any folded or closed issue.

## Relationship to other skills

- [`triage-issue`](../triage-issue/SKILL.md) — owns the per-issue verdict
  vocabulary and label mutation; this skill only re-groups.
- [`batch-scheduler`](../batch-scheduler/SKILL.md) — owns `## Surfaces` and
  `inFlight` evidence this skill consumes.
- [`unit-lane`](../unit-lane/SKILL.md) — receives promoted features and bounded
  umbrellas; this skill creates no units, worktrees, or PRs.

## Portability

Preamble + no-slash-menu fallback: owned by
[`PORTABILITY.md`](../orchestration-envelope/references/PORTABILITY.md) — this
section keeps only its own fallbacks:

- **No forge CLI or remote** — use the local Markdown / `docs/ROADMAP.md`
  fallback; preview and consent rules are unchanged.
- **No forge relation API** — treat `## Dependencies` prose as the declared
  graph and report missing native relations instead of guessing.

## Done when

- Every open issue carries exactly one verdict with evidence, and the report
  names the four buckets (in-progress/excluded · blocked · fixed-on-tree ·
  foldable).
- The preview table and exact commands were printed with an `open-questions@1`
  consent block; mutations ran only on confirmed `--apply`.
- Every applied fold carries the umbrella, child links, labels, roadmap rows,
  and `runner docs-generate --check` PASS; every closure cites this session's
  reproduction output.

→ Next: `/triage-issue <n1 + n2 + …>` — triage the consolidated backlog before planning
  · `/batch-scheduler` — plan parallel lanes over the consolidated open set
  · `/unit-lane --from-issue <NNN>` — promote an oversized group to a phased feature
