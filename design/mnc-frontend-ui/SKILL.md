---
name: mnc-frontend-ui
description: 'Build UI with the project''s design tokens and components, every state covered (empty, loading, error, success), responsive at 375, 768 and 1440 px. Use when writing or changing screens and components.'
---

# Build the UI

> Department: **Frontend** · Phase: `build` · Part of [Agent MNC](https://github.com/Amon20044/agent-MnC)

## Procedure

1. Find what exists: design tokens (colors, spacing, type scale), the component library, and similar screens. Reuse before you create.
2. For each screen or component, build every state: empty, loading, error, partial data, success, and long text.
3. Layout: mobile first; check at 375, 768 and 1440 px wide.
4. Semantics: real buttons and links, labels on inputs, headings in order, alt text on meaningful images.
5. Keep logic out of components where the repo has a pattern for it (hooks, stores, view models).
6. Write a component or unit test for each piece of logic, and add the main flow to `mnc-e2e`.
7. Run `mnc-ux-review` before calling it done.

## Rules

- No new colors, font sizes or spacing values outside the tokens without saying why.
- No layout shift on load: reserve space for images and async content.

## Log it

Run these after the work, so the ledger and the event log stay true:

```bash
mnc event frontend build "UI built"
```

If `mnc` is not on your PATH, use `python3 ~/.mnc/bin/mnc.py` (Windows: `py %USERPROFILE%\.mnc\bin\mnc.py`).
