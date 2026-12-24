---
name: app-reviewer
version: 2.0.1
description: End-to-end audit of an existing website, web app or native app - run it, capture real screens, walk the top flows, judge layout, visual design, motion, platform conformance, accessibility, performance, SEO, security and structure, then report ranked findings. Proposes, never edits. Use when asked to review, audit or critique a running site or web or native app; not for polishing one component or backend latency.
---

# App Reviewer

Reviews a running product, not only its code. The design rules it judges against live in [ui-ux-architect](../../frontend/ui-ux-architect/SKILL.md); this skill is the procedure and the report. Report format and measurement snippets in [RECIPES.md](RECIPES.md).

## 1. Ground rules

- **Propose, never edit.** Fixes are a separate task the user starts.
- **Evidence for every finding**: a screenshot, a measurement, a reproduction or `file:line`. A dead-code finding is confirmed by a whole-repository search first ([RECIPES §9](RECIPES.md#9-triage-before-reporting)). A claim about what renders comes from a browser, never from reading source.
- **Say what was not checked**, and why. An unrun check is not a pass.
- **Wait before you read a state.** Let transitions end and retries finish before judging focus, an error or a loading state: a focus ring read mid-transition, or an error judged before the request's retries, is a false finding. Confirm a focus or state claim with a screenshot taken after the wait.
- **Check the code before reporting a bug.** A behaviour that looks wrong may be deliberate: a fade on a scroll container is not clipping, and a reduced-motion branch is not missing motion. Read the code and the product's own notes first.
- **Judge against the product's own system first.** Its tokens, components and conventions are the standard; the house defaults fill the gaps. Taste alone is not a finding.
- **Careful with real systems**: use a test account and test data; do not submit, delete, pay or send on production. Ask before load or security testing.

## 2. Scope and inventory

Agree on three things, asking only what the repository cannot answer: which product and environment, which users and top tasks, and what prompted the review.

Then inventory: routes and their archetypes ([LAYOUT §2](../../frontend/ui-ux-architect/LAYOUT.md#2-page-archetypes)), framework and rendering mode per route, design system, roles and auth, languages, themes, supported devices, and the target platform/form-factor matrix ([PLATFORMS §1](../../frontend/ui-ux-architect/PLATFORMS.md#1-decide-the-target-matrix-first)).

On a large app, review the top tasks and one screen per archetype, and list what was sampled out.

## 3. Run it and capture

Start the app on mock or demo data when it has it, write one manifest (routes, widths, themes, sign-in, a `ready` selector per route) and run [scripts/capture.py](scripts/capture.py). Widths 390 and 1440 first; add 320, 768 and 1920 for screens that raise doubt. Manifest and options in [RECIPES §3](RECIPES.md#3-capture).

For native apps, capture the same manifest from the simulator, emulator or device (Android `adb exec-out screencap -p`, iOS `xcrun simctl io booted screenshot`, desktop window capture), plus the platform's accessibility inspector and keyboard/pointer pass. Do not claim a native screen from source alone.

**Spend tokens in this order:**

1. `report.md`: overflow, axe, console and request errors, small targets, layout shift. Clean routes are silent.
2. One contact sheet per width: layout, hierarchy, consistency across screens.
3. A single screenshot or crop, only for a screen the first two flagged or where small text matters.

Loading, empty and error states need forced responses ([RECIPES §4](RECIPES.md#4-forcing-states)). For a change that should not move the look, compare two captures pixel by pixel ([RECIPES §10](RECIPES.md#10-before-and-after)). A manifest worth keeping lives in the reviewed repository; captures never do.

## 4. Flows

Walk each top task three times: mouse, keyboard only, phone-sized touch. Apply [FLOW review checks](../../frontend/ui-ux-architect/FLOW.md#review-checks), unhappy paths included. The capture script never clicks: drive flows with Playwright CLI when installed ([RECIPES §7](RECIPES.md#7-driving-flows)).

## 5. Layout and visual design

Apply [LAYOUT review checks](../../frontend/ui-ux-architect/LAYOUT.md#review-checks), [VISUAL review checks](../../frontend/ui-ux-architect/VISUAL.md#review-checks) and [PLATFORMS conformance checks](../../frontend/ui-ux-architect/PLATFORMS.md#5-platform-conformance-checks) to the captures. Compare sibling screens side by side: inconsistency is only visible together. Name the problem and its effect on the user, not "looks dated". For the type, color, radius and control inventory of a design system, run [scripts/inventory.py](scripts/inventory.py) ([RECIPES §11](RECIPES.md#11-design-inventory)).

## 6. Motion and smoothness

Apply [MOTION review checks](../../frontend/ui-ux-architect/MOTION.md#review-checks) with CPU and network throttling. Screenshots cannot show this: record a trace or video, or say it was not checked.

## 7. Accessibility

Run axe on every captured screen and theme, then do by hand what it cannot: keyboard order and traps, focus visibility, names that make sense, zoom 200%, reduced motion, a screen reader pass on the main flow. The bar is [ui-ux-architect §1](../../frontend/ui-ux-architect/SKILL.md#1-accessibility-floor---wcag-22-aa). Automated tools find only part of the problems; a clean run is not conformance.

## 8. Performance

- Measure LCP, CLS and a lab proxy for INP (Total Blocking Time) on the main routes against [MOTION §1](../../frontend/ui-ux-architect/MOTION.md#1-budgets). Lab numbers are not field data; use real-user data when it exists and say which you used.
- Check transfer and parsed JavaScript per route, request waterfalls, image and font weight, caching headers, third-party scripts.
- Measure a production build. A development server's numbers are meaningless.
- Server-side slowness goes to [performance-reviewer](../performance-reviewer/SKILL.md).

## 9. Discoverability (public pages only)

Title and description per page, one `h1`, canonical URL, `robots` and sitemap, social preview tags, structured data where it applies, content present without client JavaScript for pages meant to be indexed, real 404 status. Skip for apps behind sign-in and say so. For the deep procedure - scripted extraction on the built dist, live probes, and the sourced checklist - use [seo-reviewer](../seo-reviewer/SKILL.md).

## 10. Security surface

Look at what the browser shows: secrets or keys in bundles and source maps, tokens in `localStorage` or URLs, missing security headers (CSP, HSTS, `frame-ancestors`), cookie flags, authorization enforced only by hiding UI. Anything deeper is a [security-reviewer](../security-reviewer/SKILL.md) pass.

## 11. Structure and code

Run the stylesheet gate on the sources ([RECIPES §8](RECIPES.md#8-stylesheet-gate)) and triage each finding before reporting it ([RECIPES §9](RECIPES.md#9-triage-before-reporting)). Check the code against the framework's skill ([react](../../frameworks/react-architect/SKILL.md), [nextjs](../../frameworks/nextjs-architect/SKILL.md), [astro](../../frameworks/astro-architect/SKILL.md)): boundaries, data fetching, state placement, duplicated components that should be one, hand-written styles where a token exists, tests on the top flows. Report what makes the next change expensive. Dead code and duplication in depth: [codebase-hygiene-reviewer](../codebase-hygiene-reviewer/SKILL.md).

## 12. Report

Format and severity rubric in [RECIPES §1](RECIPES.md#1-report-format). Rules:

- **Verdict first**, then findings ranked by effect on users.
- **Group by root cause**: one finding for "no spacing scale", not forty.
- **Each finding**: severity, area, where, evidence, effect, fix, rough effort.
- **Include what works**, so a fix does not remove it.
- **Order the fixes**: quick wins, then shared causes (tokens, components), then structural work.
- **Run the evaluator loop when iterating:** separate review from generation, grade each iteration against the written criteria, send detailed failing evidence to the change task, and re-capture after fixes ([AGENTIC_DESIGN](../../frontend/ui-ux-architect/AGENTIC_DESIGN.md)).
