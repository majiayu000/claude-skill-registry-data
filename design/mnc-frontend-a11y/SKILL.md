---
name: mnc-frontend-a11y
description: 'Fix accessibility issues to WCAG 2.2 AA: semantics, labels, keyboard, focus, contrast, motion. Use when axe or a review finds issues, or when building forms, dialogs and menus.'
---

# Accessibility fixes

> Department: **Frontend** · Phase: `build` · Part of [Agent MNC](https://github.com/Amon20044/agent-MnC)

## Procedure

1. Run axe-core inside ego lite (`mnc-e2e` template `a11y.mjs`) and list issues by impact (critical, serious, moderate).
2. Fix in this order:
   1. native elements over ARIA (a `button`, not a `div` with a click handler);
   2. names: every input has a label, every icon button has an accessible name;
   3. keyboard: tab order follows the visual order; dialogs trap focus and return it on close; Escape closes;
   4. focus: visible focus style on every control;
   5. contrast: fix tokens, not single components;
   6. motion: respect `prefers-reduced-motion`.
3. For custom widgets (combobox, tabs, menu), follow the WAI-ARIA Authoring Practices pattern for that widget.
4. Re-run axe and the keyboard pass. Record before and after counts in `.mnc/evidence/ui-review.md`.

## Log it

Run these after the work, so the ledger and the event log stay true:

```bash
mnc event frontend build "a11y fixed"
```

If `mnc` is not on your PATH, use `python3 ~/.mnc/bin/mnc.py` (Windows: `py %USERPROFILE%\.mnc\bin\mnc.py`).
