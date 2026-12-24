---
name: debug-loop
description: Use when the user says "/ecx:debug-loop", "/debug-loop", "debug this failure", "find the root cause", or "figure out why this broke".
---

# /ecx:debug-loop

If the `superpowers:systematic-debugging` skill is installed, follow it for the method and use this skill for the reproduction check and the report. If it is not, use the steps below.

1. **Build a reproduction loop first.** Capture expected vs actual, the exact command, inputs and environment. The loop must be: able to go red on the bug, deterministic, fast (seconds, not minutes) and runnable by you without the user. Pick the smallest that qualifies: a failing test, a script, a `curl`, or `git bisect run` over a regression range. If you can't build one, say what you tried and which evidence is missing.
2. **One hypothesis at a time.** Write the hypothesis, the predicted observation and one experiment. Change one variable. Save the exact command and output, and say whether it confirmed, rejected or left the hypothesis open.
3. **After a failed hypothesis**, revert only your temporary changes and let the new evidence choose the next one. After three failed fixes, stop guessing: offer `/codex:rescue` for an independent diagnosis from Codex (when the Codex plugin is installed), or ask the user for the specific evidence needed.
4. **Fix and prove.** Apply the smallest in-scope fix, rerun the reproduction loop, one neighbouring case and the repo's required checks. Report whether the observed behaviour actually changed.

## Output

```text
Reproduction: <command, expected, actual>
Experiments:
1. <hypothesis, prediction, command, output, verdict>
Root cause: <evidence-backed mechanism, or unresolved>
Fix: <smallest change and location, or none>
Verification: <reproduction and regression checks with results>
Next action: <remaining risk or specific question, if needed>
```

## Rules

- An unrelated green test is not a reproduction.
- Don't disable validation, swallow errors or redesign adjacent code to make a failure disappear.
- Keep the user's working changes intact. Run experiments that create files or touch data in isolated state.
