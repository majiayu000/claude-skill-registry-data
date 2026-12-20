---
name: mnc-persistent
description: 'Work through a long task without stopping early: keep a progress file, re-check the brief each step, and only stop when done-when is proven or a real blocker needs the user. Use for multi-hour tasks or when the user asks the agent to keep going.'
---

# Keep going until it is done

> Department: **Review, release and memory** · Phase: `build` · Part of [Agent MNC](https://github.com/Amon20044/agent-MnC)

## Procedure

1. Keep `.mnc/progress.md`: the brief's done-when list with a status per item, the current step and the next three steps.
2. After each step, update it and re-read the brief.
3. When blocked: try another approach within scope; if the blocker affects only part, finish the rest.
4. Stop only when every done-when item is proven, or a blocker needs the user's decision. Then ask one clear question.
5. If the session will end (context or time), write the handover into `progress.md` so the next session continues from it.

## Log it

Run these after the work, so the ledger and the event log stay true:

```bash
mnc event review build "progress saved"
```

If `mnc` is not on your PATH, use `python3 ~/.mnc/bin/mnc.py` (Windows: `py %USERPROFILE%\.mnc\bin\mnc.py`).
