---
name: brand-identity-designer
version: 1.1.1
description: Visual identity and logo system design in dated proposal rounds - audit legacy assets, define palette, type and shape tokens, iterate lockups and short marks at small sizes, test contrast, clear space and rights, export vector masters and record ADRs. Use when auditing a brand, creating or refining a logo, choosing tokens or writing usage rules.
---

# Brand identity designer

Produces an identity system a human can compare and approve: evidence from existing assets,
tokens, vector masters, usage rules and an ADR for decisions that are hard to reverse. Works
with [mockup-kit](../../frontend/mockup-kit/SKILL.md) for dated galleries. Companion skills:
`frontend-design` (an official external skill, where installed) for distinctive visual direction, [svg-designer](../svg-designer/SKILL.md)
for vector master hygiene, outlining and linting, [ui-ux-architect](../../frontend/ui-ux-architect/SKILL.md)
for accessibility and token implementation, [docs-architect](../../workflows/docs-architect/SKILL.md)
for ADRs, and [social-post-designer](../social-post-designer/SKILL.md) for templates that use
the tokens.

## 1. Start with evidence, not taste

- Inventory every existing asset before drawing: logo files (formats, dimensions, variants),
  raw and role colours, fonts, shapes, icons, templates and where each is used.
- Build a contact sheet at real sizes (avatar, header, watermark, print). Record source path,
  format, dimensions and defects for each item.
- Name one problem per finding and separate it from preference: wrong colour, typo, missing
  short mark, third-party mark, raster-only, tiny text, inconsistent headers, low contrast.
- Mark which files are canonical and which are forbidden. Never assume the newest file is
  correct, and never treat a hand-edited raster as the source of truth.
- If the existing identity works, keep its equity and fix the defects instead of redesigning
  for novelty.

## 2. Define what the identity must do

- List the surfaces before choosing a look: circle avatar at 110 px and 32 px, favicon at 16
  and 32 px, watermark, header, social post, signage, print, one-colour stamp, dark and light
  grounds.
- List constraints: legal marks (manufacturer logos, real people, licensed fonts and photos),
  recognised audience cues, accessibility, production budget and who maintains the files.
- Ask the owner to confirm the hard-to-reverse choices: name, logo system, palette and type.
  Do not pick them silently.
- Choose one distinctive device from the subject's world (a cut, a plate, a tool mark, a
  rhythm) instead of a generic gradient, rounded card or sparkle.

## 3. Build a system, not a single logo

- **Tokens first.** Keep raw values separate from semantic roles: background, surface, text,
  muted, line, accent, on-accent, highlight, buttons. Four to six core values are usually
  enough.
- **Catalogue the system.** When the identity spans several surfaces or apps, keep one registry
  of style layers, palettes and themes (name, selector, source path, status) beside the assets.
  App-local overrides name the gap they cover; the catalogue is updated in the same change as a
  palette or token, not re-described from memory.
- **Palette.** One primary accent, one dark, one light and one highlight. Document semantic
  pairs and two or three grounded palettes (light, dark, accent ground) instead of one
  accidental combination. When print or signage is in scope, check CMYK and spot-ink gamut
  before locking vivid sRGB accents and record print equivalents beside the hex tokens.
- **Type.** At most two families plus a monospace face for codes and numbers. Assign display,
  body and data roles. Check licences, weights, fallbacks and line length; do not depend on a
  weight the licence does not cover.
- **Shape.** Pick one repeatable geometry (corner cut, radius, notch, grid) and apply it to
  logo plates, tags, cards and frames. If every component has its own radius, there is no
  shape system.
- **Scale.** Define spacing and sizes as tokens and test the smallest real surface before
  polishing the largest one.
- Keep brand facts in one brand skill or file, not copied into every template.

## 4. Iterate logos in dated rounds

- Cover four roles, not many variations of one: vertical lockup, horizontal lockup, short
  mark and one-colour mark. Each role has one use and one minimum size.
- Work in rounds with [mockup-kit](../../frontend/mockup-kit/SKILL.md): dated folder, one
  `index.html` gallery, `pv-bar` axes for ground or context, one recommendation with a reason
  and a short round README. Show at most three directions per round unless the owner asks for
  more.
- Test every candidate on white, dark, the brand accent and a single-colour surface, then at
  real pixels: 110 px avatar circle, 32 px comment or favicon, 16 px favicon and the lockup at
  its minimum width with clear space drawn.
- Show the mark in context: post header, watermark, app avatar, receipt or sticker. Reject a
  concept that only works large or only on a light ground.
- Keep the work honest: no third-party logo beside the brand mark, no real person's likeness
  without a release and no generated imitation of a known mark. Never keep a legacy file with
  a typo or the wrong colour in circulation.

## 5. Test before anyone approves

- **Contrast.** Use the WCAG 2.2 AA thresholds for text and interface: 4.5:1 for normal text,
  3:1 for large text (at least 24 px, or 18.66 px bold) and 3:1 for meaningful boundaries and
  icons. Logotype text is exempt from SC 1.4.3, but test it anyway because a mark nobody can
  read fails the brand. Run `python3 scripts/contrast.py --pair FG:BG[:large|:ui]` on every
  documented pair; details are in [LOGO_CHECKS.md](LOGO_CHECKS.md).
- **Small-size legibility.** Render at actual pixel size, not a zoomed mockup. The short mark
  must read at 32 px and the lockup must not be used below its documented minimum width.
- **Clear space.** Equal to a named unit (wordmark bar height, mark stroke) on every side;
  show it once on the usage page.
- **Vector masters.** Follow [svg-designer](../svg-designer/SKILL.md) for `viewBox`, glyph outlining, standalone explicit hex fills (`currentColor` inline UI icons only) and `check_svg.py` gating. For SVG favicons, `apple-touch-icon` (180x180), PWA/maskable safe zones, 16-unit integer cuts, Android `ic_launcher_monochrome.xml` and CSP-safe `<head>` wiring (`/theme-init.js`), see [LOGO_CHECKS.md §6](LOGO_CHECKS.md#6-vector-master-checklist).
- **Rights and retirements.** Check trademark, likeness, font and photo licences. List every
  retired file and the one folder exports come from. One lockup system stays in circulation.

## 6. Record, hand off and verify

- The owner picks a direction in the gallery. Record hard-to-reverse decisions in an ADR with
  [docs-architect](../../workflows/docs-architect/SKILL.md): context, options, decision and
  consequences.
- Update tokens, the brand rules table, exports and every template that renders the mark.
  Re-run the template checks and compare before and after renders at avatar size.
- Put masters in one canonical folder in the product repo and document the export set, minimum
  widths, clear space, allowed grounds and the do-not-use list. Remove or quarantine retired
  marks so they cannot be picked by mistake.
- Keep the decision trail: the round folder, the ADR and the review are history, not scratch
  files.

## 7. Common failures and review

Common failures: a lockup that only reads at 200 px, an all-caps wordmark with tiny tracking,
three logo variants in live use, rounded cards everywhere, a palette that fails contrast when
used for text, a gradient or thin stroke that disappears in one colour, and a raster file
resized repeatedly instead of a vector master.

Score candidates against the 8-line rubric in
[LOGO_CHECKS.md](LOGO_CHECKS.md). A direction ships at 12/16 or more
with no 0 on distinctiveness, small-size legibility, rights or vector quality.

## Cross-skill ties

- [svg-designer](../svg-designer/SKILL.md) - pure-vector master rules, font outlining,
  avatar crop math, `check_svg.py` security/quality gate and deterministic PNG exports.
- [mockup-kit](../../frontend/mockup-kit/SKILL.md) - dated comparison pages, preview bar and
  static verification.
- [ui-ux-architect](../../frontend/ui-ux-architect/SKILL.md) - accessible tokens, roles and component
  states.
- [social-post-designer](../social-post-designer/SKILL.md) - templates and specs that consume
  the identity.
- [docs-architect](../../workflows/docs-architect/SKILL.md) - ADRs and decision records.

## Out of scope

- Website and app UI layout, components or flows: use `ui-ux-architect` and
  `landing-page-designer`.
- Illustration, mascots and photography licensing beyond brand constraints: ask the owner and
  record the answer.
