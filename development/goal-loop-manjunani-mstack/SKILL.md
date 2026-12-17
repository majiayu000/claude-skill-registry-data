---
name: goal-loop
description: Carries one goal through plan, do, check and replan rounds until fixed done-checks pass or a round or replan limit stops it, with a ledger that records every step, failure and check result. Use when the user says keep going until the tests pass, loop until it's done, don't stop till X works, or hands over a goal with a command that proves it is finished. Not for writing a plan only (use plan), carrying out an approved plan task by task (use build), proving a done claim once (use verify) or finding why a check fails (use debug).
license: MIT
metadata:
  pack: evolve
  version: 0.7.0
  needs: python3, the commands that prove the goal is done
---

# Goal loop

Produces a ledger file that shows, round by round, the plan, each step's outcome and each done-check result, and ends when every done-check passes or a limit is reached.

## Done when

- `loop.py check` ran the done-checks fixed at start, and its output, not the model's own judgement, decides whether the goal is done.
- `loop.py report` prints the history and its last line is the end state quoted in the reply.
- Every replan cites a failure the ledger recorded (a failed step's note or a failing done-check).

End in exactly one state: **pass** (every done-check passed on the latest check; already passing at the baseline is a pass with "nothing to do"), **not verified** (a done-check failed or timed out and the loop has moves left; say which check and the next move), **blocked** (a round or replan limit was reached, the done-checks changed since start, or the user must decide something; the last failure is named), or **fail** (not used by the script: a failing done-check means "not done yet", which is not verified).

## Needs

| Need | Check | If missing |
|---|---|---|
| python3 | `python3 --version` | end as blocked |
| A done-check: a shell command whose exit 0 means the goal is met | the user names it, or it is the project's test command for the goal | ask for one; propose a command and wait for a yes. Without one, end as blocked: "done" cannot be proven |
| The tools the done-checks call | run each done-check once (the baseline check does this) | a check that cannot start shows in the baseline; tell the user what is missing and end as blocked |

## Steps

The script is `scripts/loop.py` in this skill's folder. In Claude Code that is `"${CLAUDE_SKILL_DIR}/scripts/loop.py"`.

1. **Agree the done-checks and limits.** Show the user the goal in one sentence, each done-check command and the limits (default 5 rounds, 2 replans, 300 s per check). These commands will run many times, so the user confirms them once. A done-check that cannot fail (`true`, `echo ok`) proves nothing; do not use one.
2. **Start the ledger** under `.mstack/goals/` with a new file name.
   ```
   python3 scripts/loop.py start "<goal>" --done "<cmd>" [--done "<cmd>"] --ledger .mstack/goals/<name>.json [--max-rounds 5] [--max-replans 2] [--timeout 300]
   ```
3. **Baseline.** Run `python3 scripts/loop.py check --ledger <file>`. If it ends `RESULT pass`, the goal is already met: report pass with "nothing to do".
4. **Follow `next`.** After every command the last line names the next move; `python3 scripts/loop.py next --ledger <file>` repeats it.
   - **plan:** write the round's steps, each one small change with a visible result. When the dev pack's `plan` skill is installed and the round touches several files, use it and pass its file with `--from-plan`; otherwise list the steps inline.
     ```
     python3 scripts/loop.py plan --ledger <file> --step "<step 1>" --step "<step 2>"
     python3 scripts/loop.py plan --ledger <file> --from-plan .mstack/plans/<name>.md
     ```
     From round 2 on, the steps answer the failing done-checks the script named, nothing else.
   - **do step N:** do that step only. If the step has its own check (a test, a build), run it. When the dev pack's `build` skill is installed and the step is a plan task, `build` may carry it out.
     ```
     python3 scripts/loop.py record --ledger <file> --step N --status done --note "<what changed>"
     python3 scripts/loop.py record --ledger <file> --step N --status failed --note "<the error line>"
     ```
   - **replan:** a step failed. Write new steps for the rest of the round from that recorded note, and record them with `plan`. Do not retry the same step unchanged.
   - **check:** every step of the round is done. Run `check`. A pass ends the loop; otherwise `next` says plan the next round.
5. **Stop at blocked.** A limit reached or changed done-checks end the loop. Do not start a new ledger to get more rounds without the user's yes.
6. **Report.** Run `python3 scripts/loop.py report --ledger <file>`. State the end state first, then rounds and replans used, the done-check results of the last check, and for blocked the last failure and what the user could decide (raise a limit, change the goal, take over).

## Rules

- The done-checks are fixed at start. The script stores a hash of the goal, checks and limits, and a seal over the whole ledger, and ends blocked if any of them change. Never edit the ledger by hand, and never change a test, a check command or a threshold to get a pass; if a check is wrong, stop and tell the user.
- Only `loop.py check` decides done. A step recorded done is a claim; the done-check is the proof.
- A failed step's note quotes the real error, not a summary of hopes. Replans work from those notes.
- Steps change only what the goal needs. Anything destructive goes through `safe-delete`; anything that costs money or uploads asks the user first.
- When the same done-check fails the same way in two rounds, say so in the next plan and consider `debug` before another round.

## Not for

- Writing a plan for the user to approve before any work → use `plan`.
- Carrying out an approved plan with a per-task ledger → use `build`.
- Proving once that work is done → use `verify`.
- Finding the cause of one failure → use `debug`.

## Level

- beginner: explain what a done-check is, why it is fixed at start and what each `next` move means; show the ledger path.
- standard: as written.
- expert: one line per move (the `next` line and the step result) and the final report. The baseline check, every done-check run and the limits are kept at every level.
