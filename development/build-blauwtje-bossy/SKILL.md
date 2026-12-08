---
name: build
description: "Builds a planned change task by task, each proof seen failing then passing. Use when the user says 'build this', 'implement X' or 'run the plan'. Not for unknown bugs."
argument-hint: "[plan path]"
allowed-tools: Bash(cat "${CLAUDE_SKILL_DIR}/../../rules/BASE.md" "${CLAUDE_SKILL_DIR}/../../rules/CODE.md"), Bash(node "${CLAUDE_SKILL_DIR}/../../scripts/cover.mjs" *)
---

# Build

**Red, green, commit: one task per commit.**

## Before the first task

- **Branch.** Use the branch the request names, else the current one; on `main`, branch off.
- **Plan.** Commit the plan file when it sits in the checkout untracked and not ignored (`git check-ignore` fails), then copy it to `<scratch>/<topic>.md`. With no plan, the decided change is one task.
- **Run start.** Note `git rev-parse HEAD` after the plan commit.
- **Baseline.** Run the plan's `Commit check:` once. If it fails already, hand that bug to `diagnose`.

## The loop

Take the first task that no `Plan-task:` trailer in `git log` names (`<topic>/<n>`) and whose `Depends on:` tasks have landed. Repeat.

1. **Red.** Run the `Proof:`. It must fail, unless the task says `Red: none`. A proof that passes already means a wrong plan, so send it to `spec`; only a refactor passes before and after.
2. **Build.** Do a one-file task yourself. Send a larger one to a fresh `bossy:builder` with the plan copy, task number, checkout and a `<scratch>` report path; it does not commit. A `Model:` field sets its `model` and `effort`. `Files:` and the plan's facts about the code are a guide. When only the code moved, build the Acceptance where the code now is, red then green, and name the change in the report.
3. **Green.** Run the proof and the commit check yourself. Both pass: commit with a `Plan-task: <topic>/<n>` trailer, `<topic>` being the plan's file name without `.md`, or the branch name.

## When stuck

| Situation | Do |
|---|---|
| `BLOCKED` | Report the reason, stop that task, and go on with independent tasks. |
| `NEEDS ANSWER` | Ask the user, then resend the task. |
| `PLAN WRONG` | Note it in the plan and hand it to `spec`. |
| A failed proof | Give a fresh `bossy:builder` the failing lines with `model: opus` and `effort: medium`, at `opus high` when the task already ran on Opus, or on the task's model when input was missing. A second failure goes to `diagnose`. |

## Parallel tasks

Ready tasks sharing no path in `Files:` run up to 5 at once; others run singly.

1. Per task, run `git worktree add <scratch>/wt-<n> -b <topic>-<n>` from the run branch. Install the dependencies there when the proof needs them, and run red there.
2. Send each task to its own fresh `bossy:builder` in one message, with its worktree as checkout.
3. For each `DONE`, run the proof and the commit check there, then commit.
4. On the run branch, `git cherry-pick` each commit and run the commit check. On a conflict, run `git cherry-pick --abort` and rebuild that task alone.
5. Run `git worktree remove` and `git branch -D` for each.

## After the last task

1. **Cover.** Run `node "${CLAUDE_SKILL_DIR}/../../scripts/cover.mjs" <plan copy> --base <run start>`; a `NO RULE` line means `PLAN WRONG`.
2. **Success criterion.** Run the plan's `Success criterion` once; a failure gets one fix and rerun.
3. **Report** from `git log` and `git diff --stat`.

## Report

At most 5 lines, in the user's language, with its labels translated:

```text
<tasks built>
<what was proven>
<who worked>
<what was not run>
```

Next: tell the user to type `/ship`, which reviews the diff, unless they ruled out a push.

!`cat "${CLAUDE_SKILL_DIR}/../../rules/BASE.md" "${CLAUDE_SKILL_DIR}/../../rules/CODE.md"`
