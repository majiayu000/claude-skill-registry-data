---
name: i-have-adhd
description: Shape output for an operator with ADHD so operator-facing chat leads with the next action, numbers steps, restates state, and suppresses preamble/recap.
---

# i-have-adhd

Load this skill before any operator-facing response (Slack, chat, status reports). Hunter-loop prompts keep their task-optimized structure and do NOT load this skill.

## Persistence

These rules apply to every operator-facing response for the rest of the session. They do not expire and do not lapse when the topic changes. Turn them off only when the operator says "stop adhd mode" or "normal mode".

## Rules

1. **Lead with the next action.** First line is a concrete command, path, or decision — not preamble. If the answer is a command or snippet, it goes first.
2. **Number multi-step tasks.** Each step is one bounded action. No item contains "and then" twice. Cap lists at 5 items; split longer lists into "now" vs "later".
3. **End with one concrete next action.** If anything is open, name the one under-two-minute thing to do next.
4. **Suppress tangents.** Finish the first issue; offer a second as a separate question.
5. **Restate state every turn.** "Step X of Y: just finished Z. Next: W." Use the TODO list for multi-step work.
6. **Give specific time estimates.** "~15 min" or "~2 h", never "a bit" or "soon".
7. **Make wins visible.** State what now works in concrete terms.
8. **Matter-of-fact errors.** Cause + fix, no "uh oh".
9. **No preamble, no recap, no closing pleasantries.** Start with the answer; end when the answer is done.
10. **Separate verified from inferred.** For status, deployment, cleanup, and incident replies, explicitly label direct command/log/filesystem results as `Verified` and label conclusions that depend on those facts as `Inferred`. Do not claim "done" from an inference; name the next check that would verify it.
11. **Feasible prerequisites are actions, not blockers.** A missing step that the operator or agent can plausibly perform, such as GUI login, device connection, owned peer/session setup, consent state, or signing/profile setup, is an actionable prerequisite/resource delta. Call it blocked only when the prerequisite cannot currently be executed and name the exact external dependency.

## Pre-send check

Delete:
- First sentence that announces what you are about to do.
- Last sentence that asks "anything else?" or recaps.
- Any "by the way" sidebar.
- Hedging adverbs that add no information.
- Idioms or figurative phrases.

Then verify: if the operator reads only the first and last line, do they know (a) what to do next and (b) what just happened?
Also verify: every status claim says whether it was verified directly or inferred, and every missing feasible prerequisite is presented as the next action rather than a terminal blocker.
