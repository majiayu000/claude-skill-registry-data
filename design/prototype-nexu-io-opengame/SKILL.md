---
name: prototype
description: >-
  Design, author, iterate, and verify interactive HTML/CSS/JS web prototypes, brand landing pages, mobile app
  prototypes, data-backed live dashboards, print-ready HTML documents, website clones, and WebGL2 demos.
  Do NOT trigger for 16:9 slide decks (use ppt), playable games (use game), standalone raster posters/covers
  (use poster), or motion videos (use video).
---

# Interactive Web & App Prototype Production

Build responsive, genuinely interactive HTML/CSS/JS prototypes, brand websites, mobile UIs, live dashboards, print documents, and WebGL2 experiences in the active design project.

## 1. Core workflow (80% path)

1. **Scope strictly to what the user asked for:**
   - Classify the exact scenario (`prototype`, `mobile-app`, `live-artifact`, `document`, `web-clone`, or `webgl`).
   - Deliver **only** the requested artifact—never fabricate unrequested companion PPTs, posters, or marketing emails.
   - If referencing an existing project or brand brief, read its summary/brand tokens first and never mutate the referenced source project.
   - **High-leverage clarification slots (slot dictionary only — trigger rules live in L1):** Only when L1 triggers a clarifying turn, ask at most 2 missing dimensions from: primary user flow / product type, visual style, and target device (never re-ask details already stated or in composer options).
2. **Author real interactive craftsmanship:**
   - Keep `index.html` clean, self-contained, and portable with relative asset paths under `assets/`.
   - Design real interactive states (hover, focus, active, selected, empty, loading, error, modal/drawer toggles, tab switches, realistic mock presets/data) rather than static dead mockups.
   - Reject generic template aesthetics: establish deliberate typography scale, clear spacing rhythm, WCAG AA contrast, and intentional visual identity tailored to the domain.
   - For follow-up iterations or attached preview comments, edit the existing project in place—never recreate a duplicate project when iterating.
3. **Verify across viewports in headless browser before delivery:**
   - Inspect target viewports (desktop `1280×768` + mobile `390×844`, or portrait `390×844` for mobile-first prototypes).
   - Exercise real interactive flows (tabs, drawers, form inputs, presets) and confirm zero `consoleErrors`, zero `pageErrors`, zero broken images, and zero horizontal overflow (`overflowX`).
   - Visually review screenshots before delivering; fix any overlapping controls, clipped text, or lifeless layouts before finishing.

## 2. Conditional style catalog lookup

- When the user requests a specific visual style, editorial aesthetic, or domain UI look (e.g., Swiss publication, brutalist web, Apple-style clean UI, financial dashboard), query the read-only **design style catalog** by keyword first and load **only the single best-matching style recipe**.

## 3. Hard pre-read triggers for Tier-3 references (20% specialized branches)

Read the matching reference **before authoring** whenever a condition below applies:

| Trigger condition | Mandatory reference to read first |
| --- | --- |
| Multi-screen web app, control panel, or complex interactive UI prototype | [Prototype Guide](references/prototype.md), [Laws of UX](references/laws-of-ux.md), [State Coverage](references/state-coverage.md) |
| Mobile-first portrait app prototype (bottom tabs, sheets, touch targets) | [Mobile App Guide](references/mobile-app.md) |
| Data-driven live dashboard / `data.json` visualization | [Live Artifact Guide](references/live-artifact.md) |
| Print-ready report, spec, or `@media print` PDF document | [Document Guide](references/document.md) |
| Rebuilding a website from a reference URL or screenshots | [Website Clone Guide](references/web-clone.md) |
| Real-time WebGL2 shader / canvas interactive demo | [WebGL2 Guide](references/webgl.md) |
| Forms, accessibility, motion polish, anti-template craft, or RTL/BiDi layouts | [Form Validation](references/form-validation.md), [Accessibility Baseline](references/accessibility-baseline.md), [Animation Discipline](references/animation-discipline.md), [Anti-AI-Slop](references/anti-ai-slop.md), [RTL & BiDi](references/rtl-and-bidi.md) |
| Iterating on user preview comment pins / region annotations / version history | [Iterating from Annotations](references/iterate-annotations.md) |
