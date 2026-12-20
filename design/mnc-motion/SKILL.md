---
name: mnc-motion
description: 'Add purposeful UI motion: short, interruptible transitions that explain change, with reduced-motion support and no layout jank. Use when adding animation, transitions or micro-interactions.'
---

# Motion with purpose

> Department: **Frontend** · Phase: `build` · Part of [Agent MNC](https://github.com/Amon20044/agent-MnC)

## Procedure

1. Name what the motion explains: where something came from, what changed, what is loading.
2. Durations: 100 to 200 ms for small UI feedback, 200 to 400 ms for larger transitions. Ease out when entering, ease in when leaving.
3. Animate `transform` and `opacity` only, so the browser does not re-layout.
4. Make it interruptible: a second click must not queue another animation.
5. Respect reduced motion:
   ```css
   @media (prefers-reduced-motion: reduce) {
     * { animation-duration: 0.01ms !important; transition-duration: 0.01ms !important; }
   }
   ```
6. Check that CLS stays under 0.1, with the `a11y.mjs` template's numbers or the browser's performance panel.

## Rules

- No motion that blocks input or delays content the user asked for.

## Log it

Run these after the work, so the ledger and the event log stay true:

```bash
mnc event frontend build "motion added"
```

If `mnc` is not on your PATH, use `python3 ~/.mnc/bin/mnc.py` (Windows: `py %USERPROFILE%\.mnc\bin\mnc.py`).
