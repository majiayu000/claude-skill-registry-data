---
name: social-post-designer
version: 1.2.1
description: Spec-driven social media posts, carousels, stories and reels at volume - safe-zone rules, series rhythm, YAML/JSON specs rendered by HTML/CSS tokens, automated checks, critique rubric, captions, alt text and approval queue. Use when designing social templates, planning a feed or rendering posts from catalog data; not for brand identity or Remotion video.
---

# Social post designer

Posts are build output. The source is a small spec plus versioned templates and tokens; a renderer
turns them into images or video. Companion skills:
[brand-identity-designer](../brand-identity-designer/SKILL.md) for the identity,
[mockup-kit](../../frontend/mockup-kit/SKILL.md) for comparison galleries,
[ui-ux-architect](../../frontend/ui-ux-architect/SKILL.md) for accessibility,
[remotion-architect](../../frameworks/remotion-architect/SKILL.md) for motion and
[docs-architect](../../workflows/docs-architect/SKILL.md) for dated review records.

## 1. Formats and safe zones

Verify the current app and API docs before a large change; limits have moved before.

| Surface | Canvas | Rules |
| --- | --- | --- |
| Feed post | 1080x1350 (4:5) default | Headline and product inside the centre 3:4 profile crop; square 1080x1080 is legacy |
| Profile grid | Centre 3:4 crop (1012x1350 of a 4:5 post) | Headline and product must survive the crop |
| Carousel | 1080x1350 per slide | Same ratio on every slide; first slide sets the ratio; docs currently allow up to 20 slides, verify app and API |
| Story | 1080x1920 | Keep the top 250 px and bottom 340 px free of text, logo and CTA at minimum |
| Reel | 1080x1920, 9:16 | Same minimum safe zones; hook in the first 1-2 s; burn captions; 7-20 s practical, longer only if needed |
| Reel cover | 1080x1920, judged at the centre 3:4 crop | Title in the central band |
| Avatar | Circle at 110 px and 32 px | Short mark only, never the full lockup |

Publishing output is JPEG, sRGB, quality around 90. Keep PNG for review and transparency. Story
and reel stickers or link overlays can reach further than the 250/340 px minimum, so check a real
device before committing a layout. Reels are H.264/AAC MP4, yuv420p, `+faststart`, 30 fps.

## 2. Volume rules

- **Series, not one-offs.** Define 3-6 series; each has one layout, one ground colour and one
  header. The grid should read as a system even at 200 px wide.
- **Grid rhythm.** No more than two posts of the same series in a row. Plan the order, not only
  the copy.
- **One message per post.** One headline, one product or idea and one call to action; at most
  three text levels.
- **Thumbnail legibility.** On a 1080 canvas: headline at least 80 px, body at least 28 px,
  nothing under 20 px. Judge at 200 px wide before polishing details.
- **Same footer everywhere.** A consistent way to buy or ask (channel, handle or link) on every
  post; a follower should never have to guess the next step.
- **Real over stock.** Own product and customer photos with permission beat stock and generated
  scenery. Never generate the product itself: labels, part numbers and text come out wrong.

## 3. Spec-driven pipeline

1. Spec per post in YAML or JSON: series or layout, format, axes, copy fields, photo paths
   relative to the spec, variants, caption, alt text and any publish metadata.
2. Templates are HTML and CSS with tokens as CSS variables; variants are `data-*` attributes on
   the root (`data-palette`, `data-shape`, `data-logo`, `data-format`). Each template opens from
   `file://` for manual smoke preview with sample data and has no build step or CDN.
3. Serve templates over a local `127.0.0.1` HTTP server for automated headless browser checks
   and rendering: wait for `document.fonts.ready` and every image, screenshot the canvas element,
   fail on any console or page error. Chromium treats `file://` as an opaque origin, which breaks
   `<canvas>` `getImageData()` (corner-alpha checks: `SecurityError: Tainted canvases`) and
   cross-file `document.styleSheets` reads (axe/contrast), matching
   [mockup-kit](../../frontend/mockup-kit/SKILL.md). Emit PNG for review and JPEG for publishing
   from the same spec.
4. Keep variants side by side in a dated [mockup-kit](../../frontend/mockup-kit/SKILL.md) gallery
   and compare like with like. Never hand-edit a rendered image.

Small spec example (replace with the template's real fields):

```yaml
layout: product
format: portrait
palette: dark
shape: chamfer
title: Brake pad set
price: "$00.00 (sample)"
photo: ../assets/product-cutout.png
caption: "First line hook. Send us a message."
alt: "Product X, number 1234, on a dark background."
variants:
  - { format: square }
  - { palette: light, shape: sharp }
```

Template gotchas: flex and grid items default to `min-width: auto`, so text fitting needs
`min-width: 0` and `minmax(0, 1fr)` tracks. Quote values with commas in YAML. `file://` iframes
are cross-origin, so run automated DOM, canvas-alpha and stylesheet checks over local `127.0.0.1`
HTTP (or an automation frame API for manual `file://` inspection), never `contentDocument`.

## 4. Photos and assets

- Transparent cutouts sit on any ground. Flat studio backgrounds can be flood-filled from the
  border; enclosed white (handles, belt loops) and busy backgrounds need a segmentation model.
- Check alpha on cutout slots (`data-photo-mode="cutout"`) on non-white grounds: an opaque white
  corner box on a dark palette is a failed asset, not a design choice. Real-scene photography is
  intentionally opaque at all four corners.
- Product labels and part numbers must come from the real photo. Never run labelled parts through
  a generative redraw or background replacement; use pixel segmentation only.
- Mark sample prices, years, stock and fitment with the locale's marker (for example `(muestra)`
  in Spanish) and keep a publish gate that refuses specs with sample data.

## 5. Automatic checks before a person reviews

Run these on every rendered variant; a failure blocks publishing and exits non-zero. Full rules
and formulas are in [CHECKS.md](CHECKS.md).

- Output dimensions, aspect ratio, format and JPEG colour mode.
- Spelling and accents in the post language with a real dictionary; if the dictionary is
  missing, say so and do not pretend the full check passed.
- WCAG 2.2 AA contrast against the actual rendered ground: 4.5:1 normal text, 3:1 large text and
  meaningful non-text graphics. Gradients, photos and textures under text need a solid panel or
  a manual check.
- Type sizes and the 200 px thumbnail test; text inside the centre 3:4 crop; story and reel text
  inside the safe zones; horizontal safe margin.
- Cutout-slot alpha on non-white grounds; sample-data markers; missing caption or alt text.
- Rights checklist: no third-party logo beside the brand mark, no real person's likeness without
  a release, no stock photo without a licence.

## 6. Critique and improvement loop

1. **Render** the specs.
2. **Check** automatically; do not review a failed render.
3. **Critique** with the 10-line rubric in [RUBRIC.md](RUBRIC.md). A post
   ships at 14/20 or more with no 0 on stop power, honesty or rights. Propose at most three
   changes per round and write the scores to a dated review doc.
4. **Decide** in a dated mockup gallery; owner feedback becomes a token or template change and a
   hard-to-reverse decision becomes an ADR.
5. **Measure** once publishing exists: reach, saves, shares, profile visits and link or message
   taps per series and variant, weekly. Change the series mix monthly and compare like with
   like, never on one post's result.

## 7. Captions and accessibility

- The first line is the hook; about 125 characters show before "more" in the feed.
- One call to action with the same wording as the footer. Keep links in the bio or the channel
  the footer names unless the platform supports a native link sticker.
- Use 3-5 specific hashtags (product, model, place), not 30 generic tags.
- Alt text describes what is shown and includes the part number, model or key fact. A person
  approves every post, including copy and alt text, before it goes out.
- Burn captions into video; most people watch muted. Add a transcript or caption text to the
  publish record as well.

## 8. Publishing and approval queue

- Requires a professional account and a Meta app. Publishing is async via container status
  polling, and images must be sRGB JPEG (3 components; no CMYK or grayscale). Use short-lived
  signed HTTPS URLs and revoke or delete them after `FINISHED`/`ERROR` so unpublished drafts do
  not remain publicly reachable:
  - **Single image, video or Reel:** create a media container (`POST /{ig-user-id}/media`),
    poll `GET /{id}?fields=status_code` until `FINISHED` (abort or retry on `ERROR`/`EXPIRED`;
    immediate `media_publish` fails with `IN_PROGRESS` / error `9007`, especially on Reels and
    videos), then call `POST /{ig-user-id}/media_publish`.
  - **Carousel (3-step):** create each child container with `is_carousel_item=true` (pass
    per-slide `alt_text` on child image containers, never on the parent), poll every child until
    `FINISHED`, create the parent `CAROUSEL` container with `children` and `caption`, poll the
    parent until `FINISHED`, then call `media_publish`.
- Current Meta Platform Content Publishing docs allow up to 20 carousel slides and 100 API
  publishes per rolling 24 hours, where a carousel counts as one. Verify current limits for the
  API version in use; older docs and clients listed 10 carousel slides.
- The API has no scheduling. Run a local queue: `queue/<date>/` holds the approved spec, JPEG or
  MP4, caption, alt text, hashtags and publish time; publish at the time, archive the result and
  pull insights weekly. Keep credentials out of the repo.
- Licensed music cannot be added through the API; bake licensed or royalty-free audio into the
  video or add music in the app. Never publish a sample-data spec: gate on text markers and a
  human approval state.

## 9. Tooling choices

- **Still posts and carousels:** HTML/CSS with Playwright or Chromium screenshot is the default;
  it handles Grid, clip-path and custom fonts. Satori plus Resvg is an option only when serverless
  throughput matters and the CSS subset is acceptable. Sharp helps with fast PNG to JPEG
  conversion or cropping.
- **Stills to reels:** ffmpeg is enough for push-ins, cuts, crossfades and audio. Use
  [remotion-architect](../../frameworks/remotion-architect/SKILL.md) when motion design needs
  frame-accurate React compositions reusing the same tokens.
- **Captions and scheduling:** local Whisper or similar if voiceovers need timed captions; a
  self-hosted scheduler (for example Postiz or Mixpost) only when a visual calendar or approval UI
  is worth the maintenance. Do not add a service before the queue needs it.

## Cross-skill ties

- [brand-identity-designer](../brand-identity-designer/SKILL.md) - palette, type, shape and logo
  tokens consumed by the templates.
- [mockup-kit](../../frontend/mockup-kit/SKILL.md) - dated galleries, `pv-bar`, static checks.
- [ui-ux-architect](../../frontend/ui-ux-architect/SKILL.md) - contrast, focus, motion and accessibility.
- [remotion-architect](../../frameworks/remotion-architect/SKILL.md) - animated reels and
  fitment or product reveals.
- [docs-architect](../../workflows/docs-architect/SKILL.md) - review and ADR records.

## Out of scope

- Brand identity and logo decisions: use `brand-identity-designer`.
- Paid ads management, website UI and app flows.
- Frame-accurate video composition: use `remotion-architect`.
