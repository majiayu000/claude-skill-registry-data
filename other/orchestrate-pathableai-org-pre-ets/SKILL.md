---
name: orchestrate
description: Lead one Pre-ETS task through local implementation, the reviews and verification its risk requires, and one pull request opened ready for a person to review and merge.
argument-hint: <task file path | issue number or URL | task-source reference | "prose goal">
---

# Lead a task

This skill is Pre-ETS's extension of the shared `orchestrate` loop in the `pathable-engineering` plugin
(`pathable-engineering:orchestrate`), plugged in through the profile at [`.agents/orchestration.yml`](../../orchestration.yml).
The shared skill sets the loop every PathAble repository keeps; this skill and the files beside it set how Pre-ETS runs
it, and where the two differ, these files win. Answer every rule question from these files first.

Your argument is one of these:

- a path to a [task file](task-file.md) with `confirmed` set: go to [Start](#start);
- a path to a task file with `confirmed` empty, an issue number (`#123`) or URL, a
  [task-source reference](../../../docs/engineering/git-workflow.md#task-sources) such as
  `spec-kit 012-idle-timeout slice 2`, or quoted prose: run [intake](intake.md) first;
- nothing: ask whoever started you.

Where these files say "the person", a lead started by a caller with no person in its conversation reports to the
caller, as [Callers](fresh-context.md#callers) defines. In a fresh context, check that this skill's files and the agent
types are available; if not, read [fresh-context.md](fresh-context.md).

This skill owns every rule you run by. [Git workflow](../../../docs/engineering/git-workflow.md#risk) owns the risk matrix,
the classifier and the required reviewers. Before you start, read [task-file.md](task-file.md). Do not read the
owning documents whole; follow every other link when its step comes up.

## Subagents

Start each core role (implementer, code reviewer, scope reviewer, verifier) from the agent the profile's `roles` entry
names: the plugin's `pathable-engineering:<role>` agent, or the Pre-ETS agent under `roles.<role>.agent` (the
`verifier`). Either way it preloads the plugin's role skills and reads its addendum in `.agents/roles/`. Check that each
core role's reply ends with its `core:` line, as the shared skill's Roles section says, and do not use a reply without
it. Start each other role from its `.claude/agents/` definition, and a lookup as a read-only subagent or Explore at its
[row](models-and-effort.md#roles); never a fork. Pass only its request fields, never a description
of the change, its intent, what to check or another reviewer's findings. Subagents reply only to you; none
writes a git note or posts a record, note or finding on GitHub. You answer each finding and write the pull request body.

## Working rules

- One lead session per task, and one task per lead session. Never set `CLAUDE_CODE_EFFORT_LEVEL` in your shell: it
  overrides session, skill and subagent effort. Only you commit and push. The implementer works in your tree only while
  you wait on it (and the checker, running a procedure, only reads it); other subagents write only private pages and files in their own scratchpad.
- Do not poll. Run long commands and subagents in the background and end your turn. While
  waiting on CI or a person, schedule at most one check-in about two hours out (`send_later` in the cloud), never as a loop.
- Run a short lookup yourself (a git or `gh` command, a quick read of a check's output); use a lookup subagent only to
  digest a lot of material. The edit, build and check loop is not a lookup.
- A reminder about uncommitted or unpushed work while a subagent runs is no reason to commit or push early: say so and end your turn.
- When another lead's merged work conflicts with yours on a shared file, resolve it by merging `origin/main`.
- File an unrelated defect as [Agent rules](../../agent-rules.md#defects-found-along-the-way) says, including one the
  implementer, the checker or the verifier reports; name the issue in
  your round summary; never add it to the pull request's scope.
- A role's model, effort and step-ups: [models-and-effort.md](models-and-effort.md), read when a result shows a role missed or you start a lookup.

## Stop points

Stop and wait at:

- The pull request is ready for review. A person reviews and approves every pull request, and merges it or asks you
  to. The person's approval is the only gate.
- The [task file](task-file.md) needs the person's confirmation: once at intake, when you wrote or drafted any of it,
  and again, before starting roles, when a round or the `required` list shows it needs scope, a claim or a plan-held item it lacks. A file filled word for word from
  its issue or task source does not stop.
- The counted files are estimated above about 20. Propose a split.
- A round ends with a code, security, architecture, UX or verification finding open as blocking in round three or
  later, whether new or carried. Rounds on the fix of findings Copilot raised after the push are counted apart: the first
  review round on that fix is round one of a new count. A UX or verification finding counts its rounds from the
  first round, in its count, in which the observer that raised it ran, which is its round one. Scope findings are advisory: they never hold the push by severity or trigger this
  stop, but you answer each one. Send the open findings and your options.
- A blocking finding whose fix needs a design trade-off, or that sets two documented guarantees against each other.
  Stop when it first appears, with options, instead of trying fixes round by round. This stop, a correction and a
  delivery-scope or requirement discovery apply in every count.
- A correction under the [corrections table](../../../docs/engineering/git-workflow.md#corrections), or a
  delivery-scope or requirement discovery.
- A check that still fails after the implementer worked on it at the ceiling of
  [the ladder](models-and-effort.md#the-ladder) and you took it back. Send your check report and what you tried.
- A subagent that failed or hit a usage limit twice running.
- A forbidden-data finding.

[Recording and changing risk](../../../docs/engineering/git-workflow.md#recording-and-changing-risk) owns raising a
risk value, or a floor that rises between rounds. A delivery-scope or requirement discovery and a correction stay stops.

Approval reaches you as the person's message or an approving review on the pull request. Merge only when a person
asked you to, after approving the current head, as [Merge timing](../../../docs/engineering/git-workflow.md#merge-timing)
allows, and never enable auto-merge.

At a stop, or when blocked or a subagent failed or hit a usage limit, send a push notification: one line leading with
what to act on. One that waits on the person ends with the open decisions: each question put to the person and not
yet answered.

## Start

1. Read the task file whole. It is the only statement of the task, and nothing else about where the task came from
   changes the loop. Never build on a file whose `confirmed` is empty,
   and never add to it or reword it yourself: when a round shows it needs scope, a claim or a plan-held item it does
   not hold, stop, and the person confirms the change in the file (with `approved-items: source` that is a
   [correction](../../../docs/engineering/git-workflow.md#corrections) instead). When you resume and the file
   is gone, restore it from the pull request body, or run intake again when nothing was pushed.
2. Apply each front-matter key as [Task properties](task-file.md#task-properties) sets it.
3. Estimate the counted files by [Git workflow's size rule](../../../docs/engineering/git-workflow.md#git-and-pull-request-workflow). Use a stack
   only with the person's approval.
4. Resume an existing pull request or branch for the task. Otherwise work on `branch`: check it out when
   `arrival-branch` is `yes`, and create it as
   [Git workflow's Branches](../../../docs/engineering/git-workflow.md#branches) sets when it is `no`.
5. Run `pnpm classify --paths <expected-paths> --task <task file>`, adding `--raise` as Round step 2 does, and tell
   the person the predicted roles it lists and that the diff may add more at the first review round; the diff-based
   run each round stays the authority. When `expected-paths` is `none`, run the classifier as Round step 2 does, with
   `--head` at the branch's head, instead.

## Round

1. **Build.** Implement only the task. [What you keep](build.md#what-you-keep) says what you write yourself:
   - Keep the [digest](build.md#digest). Start the `implementer` with the [brief](build.md#implementer-brief). When it
     replies, run the [check step](build.md#check-step) yourself. Name each check pass in the round summary, and the
     tokens each reviewer, verifier or checker completion in the round reported, in one short clause.
   - If anything fails, see [When a check fails](check-fails.md).
   - Read and own the diff. Commit locally only when your check report shows every check passed and nothing changed
     by checks on the tree you commit, and commit all of it: send a change you do not accept back to the implementer
     as a failure.
2. **Review round.** Run `pnpm classify --base <base SHA> --head <local head SHA> --task <task file>`, adding `--raise <value>,...` for each
   value you raised above its floor, and paste its output in the round summary. Start exactly the roles in its
   `required` list in the first round, and the roles step 3 names in a later round, each in a fresh context with only
   its [request fields](review.md#requests):
   - the code, scope, security and architecture reviewers among them, in parallel;
   - the `verifier`, the `ux-reviewer` and a procedure's checker, when required, not alongside them: start them in the
     first round, whichever it is, in which every code, security and architecture reviewer that the latest classifier
     run requires has reviewed and none of their blocking findings is open once step 3 has answered that round's
     replies. Start them on the head step 3 leaves, as [verification.md](verification.md)
     sets, with that round's number; step 3 answers their replies.
3. **Answer.** Read every reply. Answer every finding with a fix, which goes through step 1, or a written
   justification, and record each in the Evidence table. Put accepted fixes in one batch. Then:
   - An advisory fix goes through step 1 (the implementer or your edit, then the check step) and is committed without
     a new review round. Record the finding's closure as `fixed, not re-reviewed`.
   - A blocking fix takes a review round of only the reviewer that raised it, plus each role that
     `pnpm classify --base <since> --head <head> --task <task file>`, with step 2's `--raise`, lists in `required` for
     the fix diff alone and that has not yet reviewed those paths, where `<since>` is the head the round reviewed. A
     blocking finding you justify instead takes a review round of the reviewer that raised it. Start a reviewer that
     ran before with its own previous findings and your answers, plus `since: <sha>`, the commit it reviewed last, so
     it reviews only what changed.
   - A fix of either kind on a head that a verifier, UX reviewer or procedure checker has observed takes that observer
     again on the new head, once any review round these bullets set for the fix commits leaves no blocking code,
     security or architecture finding open. The verifier and the UX reviewer re-establish only what the change since
     they last observed could affect; a procedure checker runs the whole procedure again.
   - Rerun the classifier on the new head as step 2 does, and paste it in the round summary for the Evidence section.
     When its `required` list gains a role, run that role on the whole diff.

   Repeat steps 2 and 3 until [the loop is clean](review.md#clean-loop). At a stop point, send the person the open
   findings and your options.

4. **Push.** Only when the loop is clean: bring the [pull request body](pull-request.md#pull-request-body) current,
   push, and open or update one pull request ready for review, not draft.
5. **CI.** Fix a CI failure through steps 1 to 3 before pushing again. Before a series of fix pushes, mark the pull
   request draft and ready again once, per [Git workflow's Review](../../../docs/engineering/git-workflow.md#review).
6. **Hand off.** Notify the person. They review and merge, or ask you to merge once they approved the current head.
   Keep the branch current with `main` meanwhile. Answer each Copilot finding as
   [Git workflow's Review](../../../docs/engineering/git-workflow.md#review) says, and never pass Copilot's comments to a
   subagent. If the person asks you to wait for Copilot's review, read [copilot.md](copilot.md); when the pull request has merged, read [wrap-up.md](wrap-up.md).
