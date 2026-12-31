---
name: browser-visual-testing
description: 'Verify websites in real browsers with responsive screenshots and interaction checks; detect visual regressions, broken assets, console errors, keyboard/focus issues, and reduced-motion failures. Use when asked to test a page visually, check browser rendering, test responsive layouts, or validate a UI before deployment. Also matches: Playwright, visual testing, screenshot comparison, browser testing, responsive QA, test in browser.'
license: MIT
metadata:
  author: adrianmikigo-cloud
  version: "1.0.0"
---

# Browser Visual Testing

Use an already configured browser automation tool or the repository's existing test dependencies. Do not install a new browser or test framework without approval. When browser tooling is absent, report the limitation and run only the static/HTTP checks that are actually available.

## Test setup

1. Start the site through HTTP, not `file://`; use the project's documented command and bind to `0.0.0.0` for hosted previews.
2. Determine the correct base path (including GitHub Pages repository subpaths) and check that CSS, modules, images, fonts, and navigation requests stay under it.
3. Use stable viewports: narrow phone (390×844), tablet (768×1024), desktop (1440×900), plus a short viewport if the interface has fixed controls.
4. Reset cookies/localStorage between baseline and persisted-preference tests.

## Core browser scenarios

- Load the default route and each directly-linkable state; check the expected active selection and no console/page errors.
- Exercise primary navigation, dialogs/drawers, selectors, filters, galleries, forms, keyboard shortcuts, Escape, Tab/Shift+Tab, and focus restoration.
- Check touch-size controls and prevent horizontal overflow at narrow widths.
- Emulate `prefers-reduced-motion: reduce`; confirm decorative motion stops while state changes and content remain usable.
- Verify that saved preferences persist, URL state is shareable, invalid query values safely fall back, and reset restores defaults.
- Scroll to the footer; catch missing/lazy images, layout jumps, sticky/fixed overlap, and footer occlusion.

## Visual regression practice

- Capture a baseline only after fonts and key images are ready; use a stable deterministic state.
- Compare screenshots with consistent viewport, browser version, device scale factor, locale, and reduced-motion setting.
- Mask only genuinely nondeterministic regions (timestamps, randomized artwork); do not mask layout, text, navigation, or interactions.
- Review diffs at 100% scale and inspect the actual browser page before accepting a baseline update.
- Keep screenshots and traces in the project's established test-artifact directory; avoid committing large binaries unless requested.

## Accessibility observations

- Test the full flow by keyboard, including visible focus, logical focus order, dialog focus containment and restoration.
- Check accessible names, roles, pressed/selected states, live announcements, contrast, and zoom/reflow.
- Treat automated accessibility scores as evidence, not proof of WCAG conformance; record manual checks separately.

## Reporting

For each scenario state: viewport/browser/tool, steps performed, pass/fail, relevant console/network errors, and artifact path if one was produced. Distinguish browser tests from static source checks and from production URL checks. Never say a visual test passed unless a browser actually rendered the page.
