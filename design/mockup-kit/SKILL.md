---
name: mockup-kit
version: 2.0.0
description: Standards for self-contained HTML UI mockups - dated folders, shared asset library, CSS tokens, pv-bar variant switcher, lifecycle rules, lo-fi wireframes, native screenshot baselines and static verification (check_mockups.py, snapshot.py). Use when wireframing, drawing, comparing, retrofitting or cleaning up UI mockups and proposals.
---

# Mockup architect

How to build mockups that can be compared, screenshotted and decided on. Companion to
[landing-page-designer](../landing-page-designer/SKILL.md) (what a landing page must say) and
[ui-ux-architect](../ui-ux-architect/SKILL.md) (what the shipped UI must satisfy). Lifecycle rules live in [LIFECYCLE.md](LIFECYCLE.md), method selection and lo-fi wireframes in [WIREFRAMES.md](WIREFRAMES.md), and verifier dependencies in [STACK.md](STACK.md).

## 1. Rules

- **Self-contained.** One `.html` opens from `file://`: inline or sibling CSS/JS, no build step, no CDN.
  A mockup never imports the app's code.
- **Shared assets inside the repo are allowed and preferred.** Versioned shared library at
  `mockups/_shared/vN/` holds tokens, stock mockup chrome, fonts, `pv-bar` and verification helpers.
  A round links one pinned version; "self-contained" means no build/CDN/app imports, not that every
  byte is copied per folder. Copy assets into the round only when the round is frozen/exported or needs
  a different version.
- **Dated folder** `mockups/<collection>/<YYYY-MM-DD>/`, an `index.html` gallery linking every page, a
  row in the collection README (file, what it decides) and a short round `README.md` with status,
  question, related doc, variants, verification and supersedes/superseded-by. The root
  `mockups/README.md` is a short index, not a per-round essay.
- **Tokens, not literals.** Colours, radii and fonts are CSS variables on `:root`; variants are
  `:root[data-<axis>=<value>]` blocks. Same names as the app (`--bg --card --text --muted --line --line-strong
  --accent --btn-bg --btn-fg --shadow`) so the bar and the port both work.
- **One question per page.** A page that offers options says what is being decided and recommends one.
- **Honest data.** Numbers are real or marked sample.
- **Draw, do not ship.** Mockups never touch the app's source.

## 2. Layout, sharing and lifecycle

Keep shared tokens, chrome, `pv-bar`, fonts and verifiers under versioned `mockups/_shared/vN/` (breaking changes create `vN+1`; never edit completed rounds). Track each dated round with status (`proposal`, `decided`, `shipped`, `superseded`, `dropped`), ignore capture directories (`shots/`, `.cache/`, `_captures/`), and treat 50 MB as a soft pruning threshold. Full directory tree and pruning rules in [LIFECYCLE.md](LIFECYCLE.md).

## 3. The preview bar (use it whenever a page offers options)

`assets/pv-bar.css` + `assets/pv-bar.js`; `assets/example.html` is a working page. In a repo with a
shared library, link `../../_shared/vN/pv-bar.*`; for a standalone export, copy both files next to the
mockups (or inline them). Do not link across repos.

1. Declare axes in `<script type="application/json" id="pv-config">` in `<head>`, before `pv-bar.js`. Each axis has
   `key`, `label`, `values: [{v, label, sw?}]`; the first value is the default; `when: {key, is}` shows an axis only
   while another has that value (e.g. accent only on palette B). Optionally set top-level `id` to namespace saved choices.
2. Style variants with `:root[data-<key>=<v>]`. The bar itself reads the page's tokens, so it needs no variants.
3. State is written to `<html data-<key>>`, persisted in `localStorage` as `pv:<id|pathname>:<key>` so separate mockups
   on the same origin do not overwrite each other's defaults, and forced by the query string (`?palette=b&accent=ink`).
   The query wins and is not persisted. A screenshot or parity script renders an exact variant by URL; never click in a script.
4. Add class `pv-clear` to the last section so the bar never covers content. Hide the bar in captures with
   `.pv{display:none}` (the bar root class rendered by `pv-bar.js`).
5. Accessibility: it is a `role=region` with `aria-pressed` buttons, 36px targets and a forced-colors rule. Check the
   contrast of every variant, not only the default; a variant that fails is a finding, not a footnote.

Axes worth offering: palette, corners (`soft`/`sharp`), accent, logo mark, density, theme (`light`/`dark`).
Keep each axis to what the owner can actually choose; a bar with ten axes decides nothing.

## 4. Choosing a method and lo-fi wireframes

Pick Storybook / `:catalog` for existing component-library apps (deleting losing proposal stories on promotion), `snapshot.py` + `proposal.css` for web apps without Storybook, native screenshots tiled into contact sheets for native/desktop, and HTML on app tokens for greenfield pitches. When structure is not settled yet, draw a **lo-fi wireframe** first (grayscale boxes, system font, size classes, required data states, no tokens or `pv-bar`) and promote it in the same folder. Full decision table, sunset rule and wireframe rules in [WIREFRAMES.md](WIREFRAMES.md).

## 5. Native mockup checklist

Check a native screen or round before judging it:

- [ ] Sheet, dialog, FAB, card, chip, field, button and icon-button shapes follow the platform component defaults (Android Material 3 scale: sheet/dialog 28, FAB 16, card 12, chip 8, field 4 or the product's token, button full pill); no all-square interactive layer unless flattening is a written decision.
- [ ] Brand sharpness stays on the brand layer (mark, wordmark, chart plots, hairlines, editorial type); interactive surfaces take platform shapes.
- [ ] Touch targets are platform-sized (48 dp Android, 44 pt iOS), with pressed/ripple or state-layer feedback and no hover-only affordance.
- [ ] Device frames use real platform corner radii (20-32 dp phone corners), insets/safe areas and platform chrome; never fake OS dialogs, pickers, keyboards or notifications.
- [ ] Type roles map to the platform scale (for example Material 3 type scale roles), not desktop CSS sizes shrunk into a phone frame.
- [ ] Overlays use platform elevation/shadow levels with a scrim, and surface tone separates cards from canvas.

## 6. Proposals for a screen that already exists

Do not redraw it by hand. Freeze the rendered page and write only the difference:

1. `python3 scripts/snapshot.py <url> mockups/<collection>/<date> --ready <selector>` writes `baseline.html` (scripts removed, styles and images inlined) and `proposal.css`.
2. Write each option in `proposal.css` as `:root[data-v="a"] ...`, token overrides first. Find selectors by searching `baseline.html`; do not read it whole.
3. Compare `baseline.html`, `?v=a`, `?v=b` on one contact sheet with [app-reviewer's capture script](../../quality/app-reviewer/scripts/capture.py).
4. A change of structure CSS cannot express is a small edit to a copy of the baseline; a new screen or flow is drawn by hand with the snapshot's tokens.

Whatever was on screen is in the file: snapshot mock or demo data only. For options the owner flips between, add the preview bar with a `v` axis.

## 7. Retrofit checklist (existing mockups)

1. Only pages that compare options get the bar; single-spec pages do not. Rounds with one file per option (palettes or directions generated as separate files), JS-driven switchers that set properties from a map, and canvas exports are left alone: converting them means reworking the generator, which is a separate job. If a page is generated, change the generator and regenerate, never only the output.
2. Move the page's variant colours into `data-` blocks; remove ad hoc toggles.
3. Add the config, the two assets and `pv-clear`; keep the page working with the bar removed.
4. Open it with each `?query` once; check no console errors.
5. Record the change in the collection README and the round README.

## 8. Verification bar

Static checks: run `python3 scripts/check_mockups.py <mockups-root> --round <round-dir>` (or without
`--round` for a whole-tree survey). It checks HTML parse errors, relative links, gallery coverage, page
README presence, duplicate asset hashes and a size report. Old rounds may have existing broken links;
run the strict check on the round you touched.

Browser checks:
- Full WCAG 2.2 AA axe rule set (not only contrast and target size) for every page x variant x theme.
- 1440px and 390px screenshots per variant; review them, not only the default happy path.
- No console errors, no page errors, no horizontal overflow.
- Works from `file://` (smoke load); run axe over a local static server because `file://` blocks
  cross-origin stylesheet reads that axe needs. `pv-bar` state must be forced by query string, never clicks.
- Capture output goes to an ignored/temp directory unless a reference image is deliberately committed.

A reusable browser verifier, `verify-mockup.mjs`, can live in `mockups/_shared/vN/` and read the
`pv-config` JSON to enumerate variants automatically. Dependencies (`playwright-core`, `axe-core`, Chromium binary) are listed in [STACK.md](STACK.md).
