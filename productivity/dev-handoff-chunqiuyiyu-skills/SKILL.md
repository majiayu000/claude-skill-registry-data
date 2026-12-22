---
name: dev-handoff
description: >-
  Hand off development tasks through files between two AI agent sessions working
  on the same project in Codex, Claude Code, OpenCode, or other tools. Use when
  the user requests collaboration across two windows or mentions dev-handoff.
  Supports design, execution, resumption, blocker resolution, review, and rework.
  Interpret short commands as handoff instructions only in conversations where
  this workflow is already active.
---

# Development handoff

Reply in the user's language unless asked otherwise.

Choose the role by command. Never guess or switch models.

- The architect handles design, blocker resolution, and review.
- The developer handles execution, resumption, and rework.

If the user gives no command, continue with the role and goal already established in this conversation. Otherwise, if either is unclear, ask which operation to perform.

Any two AI agent sessions can collaborate. Both must share the same working directory, with only one writer per role. Never automatically wake, poll, or launch other agents. Follow the project's `AGENTS.md` if present.

## Handoff protocol

Keep five Markdown files in `.dev-handoff/` at the project root. If the project already stores legacy handoff files in `.codex/`, continue using that directory. If both locations contain handoff files, pause and ask the user which location is authoritative. Resume after merging or migrating the records. Inspect existing files first. If an unrelated file has the same name, stop before overwriting it.

Read only the sections relevant to the current task and inspect code as needed. Never write secrets to handoff files. Limit each reply to the task ID, status, verification results, blockers, or next command.

- Only the architect writes `DISPATCH.md`, `PLAN.md`, and `DECISIONS.md`.
- Only the developer writes `PROGRESS.md` and `QUESTIONS.md`. Treat these two files as empty if initially absent.

Identify records by a project-wide unique batch ID, an increasing version number, and a stable task ID, as in `B001/v1/T01`. Preserve history and assign question IDs such as `Q01`. Write each update to a temporary file in the same directory, then atomically replace the target file.

Whenever you start or resume work, reread this `SKILL.md` and the relevant handoff records from disk. If they differ from conversation memory, follow the files on disk.

### Archive accepted batches

Keep only current or in-progress batches in `PLAN.md` and `PROGRESS.md`. Once a batch is `ACCEPTED`, each role archives its own records at its next handoff boundary, before reusing the active file. Use the `archive/` directory inside the active handoff directory.

- The architect moves the full plan to `archive/PLAN.archive.md` and keeps one line per batch in the `History` section of `DISPATCH.md` with the batch ID, accepted version, `ACCEPTED` verdict, and remaining risks. Never archive `DISPATCH.md`.
- The developer confirms acceptance in `DISPATCH.md` or its history and moves the full progress record to `archive/PROGRESS.archive.md`.

Identify the source file at the top of each archive. Preserve earlier entries and all versions of the batch. Use atomic updates and verify that the complete record is present in the archive before removing it from the active file. On retry, skip entries already archived in full.

## Architect

1. **Design.** Inspect the requirements and current implementation. If the current batch is running or awaiting pickup, leave it intact and wait for the developer to hand it back. Create a separate batch for new requirements. Write `DISPATCH.md` first, including the batch ID, version, and `DRAFT` status.
2. **Publish the plan.** In `PLAN.md`, include the same batch ID and version, goals, scope, interfaces, files, dependency order, acceptance criteria for each task, and test commands. Favor minimal changes. Limit your work to design and leave application code untouched. Set `DISPATCH.md` to `READY` as the final step.
3. **Resolve blockers.** Read the current `BLOCKED` record and open questions. For each question ID, record the decision, rationale, and affected tasks in `DECISIONS.md`. If user input is required, keep the batch blocked and ask all outstanding questions together. To republish, first set the dispatch to `DRAFT`, increment the version, and update the plan. Identify which verified results can carry forward and which tasks require retesting. Set the dispatch to `READY` last.
4. **Review.** Confirm that the current version is in `REVIEW_REQUIRED`. Check the actual files, diffs, and tests against each acceptance criterion. Distinguish the user's existing changes from the developer's work. For each defect, document its location, reproduction steps, and acceptance criteria. Assign new task IDs for rework and publish a new version as described in step 3. Set `DISPATCH.md` to `ACCEPTED` only after all checks pass. Record the scope of verification and any remaining risks.

## Developer

1. **Check the dispatch.** Start only when the dispatch is `READY` and the plan matches its batch ID and version. If required information is missing or inconsistent, report the project root and the reason, then stop. Never rerun a version already handed back as `BLOCKED` or `REVIEW_REQUIRED`. Carry forward only results explicitly approved for reuse in the new version.
2. **Execute or resume.** Record `RUNNING` in `PROGRESS.md`. Inspect the workspace and start with unfinished tasks whose dependencies are satisfied. When resuming after an interruption, check existing changes first. Implement, test, and fix according to the plan. Preserve the user's changes. For each task, record its ID, changed files, test commands, results, and status. Recheck the dispatch version before starting each task and before handing work back. If it changes, preserve progress and stop.
3. **Handle issues and rework.** Resolve routine technical issues independently. For architectural conflicts or ambiguities, append the question ID, affected tasks, evidence, and recommendation to `QUESTIONS.md`. Continue independent tasks. During rework, also verify the original functionality. Never mark an unverified task as passed.
4. **Hand back the batch.** When no actionable tasks remain, summarize the tests. If blockers remain or verification is incomplete, document the reasons and question IDs, then record `BLOCKED` in `PROGRESS.md` as the final step. If all checks pass, record `REVIEW_REQUIRED`. Stop after handing the batch back.

## Improving this workflow

Agents may edit this `SKILL.md` directly to address clear, reproducible problems observed during use. Examples include recurring ambiguity, inefficient steps, patterns in blockers worth documenting, and gaps in the protocol. Follow these rules.

1. **Evidence.** Make changes only when actual use demonstrates a problem. Avoid speculative changes.
2. **Timing.** Edit only at a handoff boundary, such as immediately after returning or picking up a batch. Avoid mid-batch edits so both sessions use the same version. You may record suggestions in the handoff files until the next boundary.
3. **Scope.** Edit the currently loaded copy of the skill, typically in the tool's installation directory, such as `~/.codex/skills/dev-handoff/SKILL.md`. If unsure, search for `dev-handoff/SKILL.md`. Make one minimal change at a time and preserve the existing structure.
4. **Contract.** Preserve the five handoff files and their ownership, role assignments, status transitions (`DRAFT`/`READY`/`RUNNING`/`BLOCKED`/`REVIEW_REQUIRED`/`ACCEPTED`), batch, version, task and question ID formats, and the front matter's `name` field. Never remove or weaken these rules. If a contract change is unavoidable, maintain compatibility with existing records or document the migration procedure.
5. **Notification.** Briefly explain the change and its rationale in the user's language. If the other session uses a separately installed copy, remind the user to synchronize it.
