---
name: mnc-ux-review
description: 'Check a UI against standard UX principles: Nielsen''s 10 heuristics, WCAG 2.2 AA, Core Web Vitals and state coverage, with screenshots at three sizes. Use before merging UI changes, or when the user asks if a screen is good.'
---

# UX review

> Department: **Frontend** · Phase: `test` · Part of [Agent MNC](https://github.com/Amon20044/agent-MnC)

## Tools

- The only browser tool is ego lite, through its `ego-browser` skill. Use it both to look by hand and to run saved check scripts (`ego-browser nodejs < script.mjs`).
- Before the first script, run `ego-browser skill` and use only the helpers your installed version lists. Do not guess helper names.
- ego lite runs on macOS and Windows, not Linux, so these checks run on a developer machine, not in the CI pipeline.
- It can use your real logins: work in a Task Space that is signed out, with test accounts only.

## Procedure

1. Capture every changed screen at 375, 768 and 1440 px wide, in each state, into `.mnc/evidence/ui/`. Use the capture helper from `ego-browser skill`. If your version cannot set the width, resize the window by hand and say so in the review.
2. Accessibility scan: run axe-core inside the page from an ego-browser script (template: `~/.agents/skills/mnc-e2e/templates/a11y.mjs`). Then a keyboard pass by hand: tab through, every control reachable, focus always visible.
3. Performance: read LCP and CLS from the page with a `PerformanceObserver` in `page.evaluate` (same template). Targets: LCP under 2.5 s, INP under 200 ms, CLS under 0.1. INP needs real interaction, so measure it by hand in the browser's developer tools.
4. Heuristics, each a yes or no with a note:
   1. visibility of system status; 2. match with the real world; 3. user control and freedom; 4. consistency; 5. error prevention; 6. recognition over recall; 7. flexibility; 8. minimal design; 9. clear error messages with a way out; 10. help where needed.
5. WCAG 2.2 AA spot checks: text contrast 4.5:1 (3:1 for large text), targets at least 24 by 24 px, no information by color alone, motion can be reduced.
6. Write `.mnc/evidence/ui-review.md`: issues by severity (blocker, major, minor), each with its screenshot and the fix.

## Rules

- Automated scans find only part of accessibility issues. The keyboard pass is not optional in medium and hardcore.

## Log it

Run these after the work, so the ledger and the event log stay true:

```bash
mnc event frontend test "UX reviewed"
```

If `mnc` is not on your PATH, use `python3 ~/.mnc/bin/mnc.py` (Windows: `py %USERPROFILE%\.mnc\bin\mnc.py`).
