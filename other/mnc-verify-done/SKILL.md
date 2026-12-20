---
name: mnc-verify-done
description: 'Check the work is really done: every Done-when item in the brief proven by its command, gates passed for the mode, nothing left half-finished, and an honest report. Use before telling the user a task is complete.'
---

# Verify it is done

> Department: **Review, release and memory** · Phase: `review` · Part of [Agent MNC](https://github.com/Amon20044/agent-MnC)

## Procedure

1. Open `.mnc/evidence/brief.md`. For each "Done when" item, run its proof and paste the result.
2. Run `mnc gate --all` and list any gate that failed or was skipped, with the reason.
3. Search the diff for leftovers: `TODO`, `FIXME`, `console.log`, `print(` debug lines, skipped tests, commented-out code.
4. Re-read the original request. Did the user ask for anything the brief missed?
5. Write `.mnc/evidence/verify-done.md`: each item with pass, fail or not checked, and why.
6. Report to the user: what is done, what is not, what you could not check. Never say "done" for something you did not run.

## Log it

Run these after the work, so the ledger and the event log stay true:

```bash
mnc event review review "done verified"
```

If `mnc` is not on your PATH, use `python3 ~/.mnc/bin/mnc.py` (Windows: `py %USERPROFILE%\.mnc\bin\mnc.py`).
