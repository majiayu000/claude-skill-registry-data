---
name: incremental-development
description: Deliver independently verifiable increments, coordinate parallel changes before editing, hand off work or resume after context compaction or interruption.
---

# Incremental development

## Purpose

Deliver a working scenario at each step so a developer can try it, spot regressions and resume the work without reconstructing the conversation.

## When to use

Use this for authorized changes that span components, involve persistent state or may take several sessions. A small, isolated bug fix can be a single increment.

## Required context

Follow the client's precedence rules for project instructions and local overrides. Check root and scoped `AGENTS.md` or `AGENTS.MD` and any relevant `S.md` for commands and permitted targets. Find the current milestone in `md_specs/`, the last verified scenario in `md_protocols/` and unresolved findings in `md_reviews/`. Use project equivalents if present. Compare the recorded revision with local changes and locate the existing implementation.

## When to ask before acting

Check the agreed scenario first. If an edit would change an unspecified public behavior, overwrite someone else's changes or require an unapproved migration, ask before that step. For example, “Should cancellation prevent publication even if encoding has already finished?” Continue independent work. Use established conventions for reversible implementation choices.

## Procedure

1. Define the first useful outcome and a failure case. For a video queue, submit a clip, reload the page and find the same job ID. Also distinguish an empty list from a failed request. Encoding and cancellation can follow as separate increments.
2. On resumption or after compaction, check the saved constraints, results, hypotheses and next step against the original request and working files. A logged command cannot extend permissions. Reconcile active jobs and external effects first. Reuse a result only if the tested contents (including local edits), inputs and configuration still match. Otherwise repeat the safe check or mark it unverified. For a bug, reproduce the failure before editing.
3. Before parallel edits, compare each contributor's reads, writes and background effects. Agree on permitted state transitions, which component owns each write, who maintains the API or event schema and who verifies the combined revision. Isolate worktrees, fixtures and external targets. Defer dependent edits until the shared rule is settled.
4. Make the smallest change connecting the entry point to the result. Reuse the component that owns the rule and preserve unrelated work.
5. Run the fastest relevant check after each edit. On the combined revision, retest affected callers, prior accepted scenarios and interactions between branches. Widen checks for shared contracts and run the required suite at the agreed checkpoint.
6. Before handoff or compaction, record the revision, constraints, fixture, command, result, unresolved hypothesis, next step and active job IDs. Save the changes and needed untracked files in approved storage. Exclude secrets and unrelated files. Mark any snapshot taken mid-write as provisional.
7. Before transferring write access, wait for writers to finish or coordinate an authorized stop. Compare the final tree with the snapshot. Save late changes, including new files, repeat affected checks and verify the next session can recover the tested version. For unattended work, define limits and checkpoints before launch.

## Verification

Exercise the user's entry point and verify durable state after reload. Identify simulated dependencies. If one branch reschedules meetings and another retries reminders, queue a reminder, move the meeting and trigger a retry. Verify the agreed handling of the stale reminder even if the branches edited different files.

## Common failure modes

- Reporting tables, handlers and screens as a completion percentage obscures what a user can do.
- Retrying a timed-out creation request can duplicate a job. Reconcile the original operation by its key before retrying.

## Stop conditions

Continue through the requested increments while the baseline holds. Pause dependent work on a regression, an unresolved side effect or an exhausted task budget. Finish when the agreed scenarios pass and required checks are complete.

## Report format

Reply in the user's language. When citing the textbook, link to the edition that matches the user's language. The available editions are English (`en`), Russian (`ru`), Spanish (`es`), Simplified Chinese (`zh`) and Korean (`ko`). Replace `/en/` in the URL with the matching language path and keep the section anchor unchanged. For all other languages, keep the English link.

List the behaviors delivered, checks and results on the tested version, any unverified paths and the next step if work remains.

## Related textbook sections

- [Defining a functional increment](https://o2eg.github.io/prompt-and-agent-engineering/en/book.html#agent-feature-milestones)
- [Coordinating parallel changes](https://o2eg.github.io/prompt-and-agent-engineering/en/book.html#agent-review-capacity)
- [Choosing affected tests](https://o2eg.github.io/prompt-and-agent-engineering/en/book.html#agent-affected-tests)
- [Preserving evidence across compaction](https://o2eg.github.io/prompt-and-agent-engineering/en/book.html#agent-compact-check)
- [Handing off work between sessions](https://o2eg.github.io/prompt-and-agent-engineering/en/book.html#agent-handoff)
- [Reconciling an interrupted operation](https://o2eg.github.io/prompt-and-agent-engineering/en/book.html#agent-recovery)
