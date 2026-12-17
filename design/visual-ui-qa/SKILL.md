---
name: visual-ui-qa
description: "Audit a running web interface for visual and interaction defects across screen sizes. Use for responsive layout checks, keyboard and pointer behavior, and verification of requested UI fixes. Skip general project QA and design advice without a runnable interface."
---

# Visual UI QA

Identify the user task and the conditions that could prevent it. An audit reports findings. When the user requests a fix, complete the change and recheck the running interface.

## Reproduce first

- Identify the route, startup instructions, affected components and other places that share them. Keep existing edits intact. Use isolated data and safe interactions. Stop before a real submission, deletion, purchase or other consequential action unless specifically authorized.
- Check the actual running build. Capture the failing state before editing. For a supplied screenshot or unavailable runtime, describe what is directly visible or supported by the code, label the limits and say which check is still needed. Avoid claiming an interaction worked from appearance alone.
- Start at the reported size and state. For responsive work include representative phone and desktop layouts. Test both sides of a relevant breakpoint and any suspect intermediate width. Also check the available width inside resizable panels.
- For phone issues, check the viewport declaration and the actual layout width. A phone can scale a desktop layout into the screen. Use mobile emulation or a device when available. Label the limits of a resized desktop browser.
- Use [the inspection checklist](references/inspection-checklist.md) for the relevant risks. Check reachable states such as long content, empty results, errors and loading. Wait for stable data, images and fonts when judging layout. Capture transient defects while they occur.

## Test what the user can do

1. Inspect the affected region. Check clipping inside containers even when the page fits. Compare visible bounds with the intended element, including sticky layers and overlays. Confirm that a visible action can actually be reached.
2. Exercise the relevant flow with a pointer and from the keyboard using normal navigation. Check focus order, activation and the resulting state. For a dialog check focus entry, dismissal and return. A forced click or a scripted focus jump can conceal a failure.
3. Match console errors and failed requests to the reproduced behavior. Record the route, viewport, state, steps, impact and a screenshot or direct browser observation. Separate observations from a suspected cause. Respect the product's existing design and avoid treating taste as a defect.

## Fix and verify

Trace a confirmed issue to layout, content, styling, state or interaction logic. For authorized fixes, use the smallest change that addresses the cause. Respect file restrictions and explain any blocked part of the fix. Verify the need for page-wide changes such as viewport settings. Preserve usable content, semantics, existing tokens and keyboard access. Simply hiding overflow or suppressing an error can conceal the defect.

Reload or rebuild as appropriate. Repeat the exact failing scenario, then check neighboring widths, other affected entry points and an ordinary case. Check for new focus, layout or console problems. Run relevant tests and add regression coverage when practical. If verification is unavailable, distinguish the edit from the unresolved check.

Lead with the outcome and the most consequential finding. Prioritize blocked tasks (P0), major usability failures (P1), moderate problems (P2) and polish (P3). Include concise reproduction evidence, corrections, retest results and material gaps. Keep private content out of captures and reports.
