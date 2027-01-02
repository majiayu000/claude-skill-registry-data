---
name: accord
description: Use when starting any work in an accord repository, when seeing where work stands, when continuing a ticket, or when a lane M ticket sits at a stage (intent, approach, plan, build, review or verify). Shows the dashboard, continues or picks up a ticket, and routes a request by intent, whether a change, a question, a brainstorm, an idea to queue, research, an existing ticket or a review.
license: MIT
argument-hint: "[request]"
kind: skill
loads: [accord/approach-approval.md, accord/approach-critique.md, accord/approach-ui.md, accord/approach.md, accord/archive.md, accord/build-no-plan.md, accord/build-waves.md, accord/build.md, accord/continue.md, accord/cycle.md, accord/epic-dependency.md, accord/ids.md, accord/intent-discuss.md, accord/intent-research.md, accord/intent.md, accord/lane-r.md, accord/lane-routes.md, accord/lane-s.md, accord/lane.md, accord/map.md, accord/new-epic.md, accord/new.md, accord/pickup.md, accord/plan-baseline.md, accord/plan-critique.md, accord/plan-legacy-round1.md, accord/plan-slices.md, accord/plan-summary.md, accord/plan.md, accord/queue.md, accord/repos.md, accord/review-classify.md, accord/review-lenses.md, accord/review-record.md, accord/review-security.md, accord/review.md, accord/route.md, accord/slices.md, accord/verify-architecture.md, accord/verify-ci.md, accord/verify-deferred.md, accord/verify-enforcement.md, accord/verify-product.md, accord/verify-report.md, accord/verify-ui.md, accord/verify-writer.md, accord/verify.md, accord/worktree.md, shared/ask.md, shared/direction.md, shared/failure.md, shared/finish.md, shared/judge.md, shared/pr-wait.md, shared/prototype.md, shared/resume.md, shared/scout.md, shared/setup.md, shared/similar.md]
---

`/accord` shows where work stands and sends each request to the file that handles it. This file holds the routes and rules; each file it names holds its steps.

First run the session check in `./worktree.md` before the dashboard. `./route.md` says where the check runs for any other text; its routes include `./archive.md` and `./cycle.md`. A failure reported in a ticket that has reached verify follows `./failure.md` by this route.

## Dashboard: `/accord` with no argument

1. Run `accord worktree clean`, then `accord dashboard --suggestions` with `--mcp-servers <names>` (the MCP servers this session has, each the part of an MCP tool name between `mcp__` and the next `__`, comma-separated, or `none`). It reads you from `git config user.email` and prints every section ranked, one count line, and the actions that apply. When it exits 2, show its message and stop. A `suggest:` line becomes a ticket only on the owner's yes, through `/accord queue`.
2. Show both outputs verbatim in a code block. Never reorder, cut, merge, or add to it, and never build a section from `accord status --json`.
3. Offer the commands the last line before any `suggest:` lines names.
   When it holds a `[set up: ...]` item, say it as `./setup.md` says.

Done when the owner has seen both outputs and the commands offered.

## A ticket named: `/accord pick-up <id>`, `/accord continue <id>`

An action applies only when the whole text after it is exactly one ticket id: the id of a ticket in `accord/tickets/`, an id that `accord status --json` lists with a `branch`, or for Continue a ticket `accord worktree open <id> --continue` finds. With none, `/accord continue ST-99` follows `./route.md` like any other text.

- At either typed form, follow `./pickup.md` for Pick up, or `./continue.md` for Continue, with that id, without showing the dashboard first.
- `/accord continue` or `/accord pick-up` with no id asks the owner for the ticket id in one question and runs, claims, creates and edits nothing.
- Continue on a ticket nobody has claimed says so, offers Pick up, and never claims it.
- Any other text, but `queue` with text after it: follow `./route.md` with the whole text after `/accord` (for `/accord continue the refactor` it is `continue the refactor`, and `/accord continue ST-2 now` is routed as text). Text in any words that asks to work on a ticket reaches Continue or Pick up through its route there; a change follows `./new.md`, and an epic, lane L, follows `./new-epic.md`.

Done when the file named for the form has taken over, or one question has been asked.

## An idea to queue: `/accord queue <idea>`

`/accord queue <idea>` follows `./queue.md` with the whole text after `queue`; at its step that titles the draft it follows `./similar.md`. With nothing after `queue`, ask the owner for the idea in one question and write nothing.

## A ticket at a stage

After `accord anchor` prints a ticket's lane and stage, read its `Stage file:` (it beats this list) and go on at the step it names. Read it again after every `/clear` or compaction, from `accord anchor` and never from memory:

- lane S: `./lane-s.md`.
- lane R: `./lane-r.md`.
- lane M, row `intent`: `./intent.md`.
- lane M, row `approach`: `./approach.md`.
- lane M, row `plan`: `./plan.md`, and `./plan-legacy-round1.md` at its step 5 for a 0.4.0 round 1.
- lane M, row `build`: `./build.md`.
- lane M, row `review`: `./review.md`.
- lane M, rows `verify` and `done`: `./verify.md`; `done` goes on at step 6.

Each stage file names the files it reads at their step: `./intent-discuss.md`, `./intent-research.md`, `./approach-ui.md` (and through it `./direction.md` and `./prototype.md`), `./approach-critique.md`, `./approach-approval.md`, `./plan-critique.md`, `./plan-baseline.md`, `./plan-slices.md`, `./plan-summary.md`, `./build-waves.md`, `./build-no-plan.md`, `./epic-dependency.md`, `./slices.md`, `./repos.md`, `./review-record.md`, `./review-security.md`, `./review-lenses.md`, `./review-classify.md`, `./verify-ci.md`, `./judge.md`, `./verify-architecture.md`, `./verify-writer.md`, `./verify-deferred.md`, `./verify-enforcement.md`, `./verify-product.md`, `./verify-report.md`, `./verify-ui.md` and `./map.md`. An `Unfinished:` line at the plan or verify stage follows `./resume.md`, as `./plan.md` step 1 and `./verify.md` step 3 say.

## Rules

- A lane only rises, except that the intent interview may move a lane M ticket whose intent is not approved to lane S in place, as `./ids.md` says. Complexity found mid-task lifts the lane: stop, say so, and re-enter at the new lane's first incomplete stage. A lane never drops once its intent is approved.
- Lanes and a ticket without `lane:` follow `./lane-routes.md` (`./lane.md`, `./scout.md`, `./finish.md`, `./pr-wait.md`).
- In lane M the main session orchestrates and never edits product code.
- Anything touching intent, a veto, an acceptance criterion, or a public interface stops the run and asks the owner. Every other decision on a ticket is a Ruling in `accord/tickets/<id>/ledger.md` under `## Rulings`, unless rule 1 makes it an owner question. Read `./ask.md` before any question to the owner.
