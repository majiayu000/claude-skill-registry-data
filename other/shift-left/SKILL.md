---
name: shift-left
description: Fixes an error the user caught, then adds the earliest check that could have caught it first and shows that check failing without the fix. Manually invoked. Use only when the user explicitly asks to shift left or invokes this skill.
disable-model-invocation: true
metadata:
  category: development
---

# Shift left

Follow this prompt from [Addy Osmani (@addyosmani)](https://x.com/addyosmani/status/2137071457217786299) for the error the user points at:

> Fix this and shift left. What could have caught this before I did? Add that, and show me that it fails without your fix.

To shift left is to move a check as early in the process as possible, to when the bug could first have been caught. Fix the error, then fix the process that let it slip through.

## Steps

1. **Fix the error.** Find the cause, not only the place where the user noticed it.
2. **Name the gap.** Say what could have caught this before the user did. Look at the checks the repo already has: one may exist but not run, or not cover this case.
3. **Add the earliest check that works.** Use the order below. Cover the whole class of mistake, not only this instance, and extend existing tooling before you add a new tool.
4. **See it fail.** Run the check without the fix and confirm that it fails because of this error. Restore the fix and confirm that it passes. Undo only your own fix, and leave the user's other changes alone.
5. **Make it run by default.** Put it in the type check, lint or test command that agents and CI already run.

## Pick the earliest check

| Check | When it catches the mistake | Use it when |
| --- | --- | --- |
| Formal check, such as TLA+ | Before there is any code | The design has tricky concurrency |
| Type or lint rule | As soon as the agent runs the type checker or linter | The mistake is visible in the code itself |
| Test in CI | Before the user reviews the code | The mistake shows only in behavior |

Prefer a type or lint rule to a test when either would work. Use a formal check only for design errors that justify it.

## Instructions are the last resort

"A line in CLAUDE.md is a request. A failing build is a check."

Write to `CLAUDE.md` or `AGENTS.md` only for what a check cannot do, such as project context or subjective decisions. Once a check covers a line, delete that line.

## Example

An agent adds an endpoint and forgets the permission check. The user catches it in review.

- **Fix only:** add the missing permission check. The same mistake can return next week on another endpoint.
- **Shift left:** also add a test that fails for any endpoint without a permission check, and run it in CI. Next time, the agent sees the failure and fixes it before review.

## Report

"A check is only a check when you've seen it fail." Show:

- the fix
- the check, where it runs, and why nothing earlier would work
- the failing output without the fix, and the passing result with it
- any instruction lines you deleted

If you could not see the check fail, say so and do not call it done. If no check can catch this error, say why.

## Credit

The practice, prompt, example and quoted lines come from Addy Osmani's post. It quotes [lauren (@poteto)](https://x.com/poteto/status/2134680206749352047): "whenever you find yourself correcting your agent, tell it to 'shift left'".
