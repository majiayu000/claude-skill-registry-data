---
name: drive-app
description: Launch the real app and use it like a user would, in a browser, desktop window, terminal or API, and capture evidence of what happened. Use to reproduce a bug, prove a feature works, take screenshots, or check a change beyond its tests.
metadata:
  stage: prove
---

# Drive the app

For a claim with no edits requested, use the [verification guide](references/verifier.md)
in this session while following the steps below.

Passing tests show that code paths behave. This shows that the product does.

1. **Look for `verify-<app>`** in the project's skills. If it exists, follow it. If the
   project has none and will need this again, offer `create-verification-skill`.
2. **Launch** with the project's documented command. Wait for a real ready sign, not a
   fixed sleep. Note every process you start.
3. **Drive** one action at a time, and look at the state after each:

   | Surface | How |
   | --- | --- |
   | Web, Electron, webview | [references/ui.md](references/ui.md) |
   | CLI or terminal UI | [references/cli.md](references/cli.md) |
   | API or service | Real HTTP requests: status, body, and the stored result |
   | Library | A small script that imports the built package |

4. **Use the real path.** No internal setters or test-only endpoints. Capture the action
   and the resulting state. Check side effects too: files, rows, messages.
5. **Try the unhappy path:** empty, invalid, repeated, interrupted.
6. **Clean up** what you started, by its process id, never by name. Keep the evidence in
   `.evidence/`, which git must ignore.

Use local or disposable data only. Production is out of bounds without the user's
explicit request.

## Output

What you did, what you saw, and where the evidence is. Verdict: `VERIFIED`,
`NOT VERIFIED` or `INCONCLUSIVE`, with the reason. Inconclusive is not a pass.
