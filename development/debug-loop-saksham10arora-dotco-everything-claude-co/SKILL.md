---
name: debug-loop
description: Use when the user says "/debug-loop", "debug this failure", "find the root cause", or "figure out why this broke".
---

# /debug-loop

1. Capture the expected behavior, actual result, exact command, inputs, environment and relevant regression range. Reduce the reproduction to the smallest repeatable case. If it cannot be reproduced, state what was attempted and which evidence is missing.
2. Write down one hypothesis, one predicted observation and one experiment. Run it without changing unrelated variables. Save the exact command and relevant output. Say whether the evidence confirmed, rejected or left the hypothesis unresolved.
3. For a failed hypothesis, revert only temporary changes you made and use the new evidence to choose the next hypothesis. After three failed hypotheses, stop and ask the user for the specific evidence or decision needed to continue. If a second ECX agent is reviewing, share the evidence on the task thread only within the user's authorized scope.
4. Once the cause is supported, apply the smallest in-scope fix. Rerun the original reproduction, a relevant neighboring case and any required repo checks. Report whether the fix actually changed the observed behavior.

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

- One hypothesis and one variable at a time. An unrelated green test is not a reproduction.
- Do not disable validation, swallow errors or redesign adjacent code to make a failure disappear.
- Keep the user's working changes intact. Use isolated state for experiments that create files or modify data.
