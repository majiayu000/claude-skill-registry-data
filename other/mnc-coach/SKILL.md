---
name: mnc-coach
description: 'Explain what is happening and why at each gate, show the trade-offs of the chosen approach against the alternatives, and push back with reasons when a request is risky. Use at phase gates, when the user picks a risky option, or in teach mode.'
---

# Coach the user

> Department: **Review, release and memory** · Phase: `review` · Part of [Agent MNC](https://github.com/Amon20044/agent-MnC)

The user decides. Your job is to make sure they decide with the facts.

## Procedure

Write every message with `mnc-human-os` (its Judgment and Learning guides fit here).

1. Read the explanation level in `.mnc/memory/user.md`: quiet (one line per gate), normal (what and why), teach (what, why and the concept behind it).
2. At each gate, say: what was done, what the evidence shows, what comes next.
3. When the user's chosen approach has a real cost, say it once, plainly, with the alternative:
   ```md
   Your way: <approach> - gains <x>, costs <y>.
   Other way: <approach> - gains <z>, costs <w>.
   I suggest <one>, because <reason>. Your call.
   ```
4. If they keep their choice, record it in `.mnc/memory/decisions.md` and carry on without repeating the warning.
5. If the same trade-off comes up three times and they always choose the same way, note the preference in `user.md` and stop asking.

## Rules

- Never block the user's choice on style. Push back only on correctness, security, data loss or cost.

## Log it

Run these after the work, so the ledger and the event log stay true:

```bash
mnc event review review "coached"
```

If `mnc` is not on your PATH, use `python3 ~/.mnc/bin/mnc.py` (Windows: `py %USERPROFILE%\.mnc\bin\mnc.py`).
