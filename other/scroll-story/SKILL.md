---
name: scroll-story
description: "Craft skill: build narrative scroll sections that earn attention without hijacking the scrollbar. Progressive CSS scroll-driven animation with fallbacks, sticky chapter layouts, composited motion only, full readability with JavaScript off, alternating dense and quiet beats, and a pass on node tools/check.mjs --tier showcase. Fires for a showcase-tier site, a product launch, a studio or maker story, or when the owner wants the page to 'unfold'."
---

# Scroll story

A scroll story is a page whose sections are chapters: each one makes one point, and the movement between them helps the visitor follow. It is not a ride. The visitor keeps the scrollbar, the content is all there without the effects, and nothing waits for an animation to finish before it can be read.

Read `content/brief.md`, `content/art-direction.md` and the chosen concept first. Keep an interactive site on `interactive` when adding a scroll story. For a brochure, agree the move to `showcase` with the owner and record it as AGENTS.md describes. Read `motion-preferences` before writing the motion.

## 1. Outline the chapters first

Write the story as five to seven beats in plain words before any CSS: what the visitor should understand, in order. Every beat is a real section of the brief (the problem, what you make, how it works, proof, the action), with the kit's own `id`s. The front-page ceiling of six sections still applies. Decide the pacing as you write:

- Alternate **dense** beats (a detailed spec, a price list, a process) with **quiet** beats (one sentence, one image, a lot of empty paper).
- One idea per screen height. If a beat needs two things said, it is two beats.
- The primary action appears in the first screen and again at the end, always reachable.

## 2. Layouts that carry a story

- **Sticky chapter**: a heading or image stays put in one column (`position: sticky; top: 4rem`) while the text beside it scrolls past. Works from 900px up; on phone, collapse to a plain stack in source order.
- **Stacked reveal**: each chapter is a full-width block that enters with a small lift and fade as it comes into view.
- **Progress rail**: a thin rule that fills as the visitor reads, drawn with `scaleX()` from a scroll timeline. It is decoration; the page makes sense without it.
- **Scrub image**: one photograph changes crop or scale slowly across a chapter. Keep the movement under 8% scale.

### Chapters are photographic and asymmetrical

On the showcase and interactive tiers, chapters are not a repeated boxed grid of equal cards. Build the story from full-bleed and broken-out photographic chapters:

- Alternate the weight of the page: a full-bleed photograph chapter (edge to edge, 70 to 100vh, local `.webp`) with the headline pinned to one side behind a directional scrim; then a narrow text chapter with a monumental figure or line offset to one column and a tall image hanging off the other; then a quiet beat of paper.
- Offset on purpose: text on columns 1 to 5 and the image bleeding off the right edge, then the mirror. Never the same left-text, right-image block three times running, and never a row of three equal bordered cards.
- Chapter headings take the display scale from `kinetic-type` (monumental, tight, `-0.03em` to `-0.05em` tracking, line height 0.92 to 1.02), with the chapter number, a date or a measurement beside it as quiet `tabular-nums` telemetry.
- Each photographic chapter keeps display type at 7:1 against the picture behind it (scrim and vignette, as in `art-direction` section 4a), checked on the lightest part of the crop, in the phone crop as well.
- On phone the chapters stack in source order, the photograph keeps its crop on the subject and the text sits on paper or on a solid scrim band beneath it.

Avoid: scroll hijacking, snap that fights the trackpad, horizontal scrolling inside a vertical page, fixed full-screen sections that trap the visitor, parallax on the text itself.

## 3. Write the motion as progressive enhancement

Plain content first, then the effect only where the browser supports it, then the effect only for people who have not asked for less motion:

```css
.chapter { opacity: 1; transform: none; }

@supports (animation-timeline: view()) {
  @media (prefers-reduced-motion: no-preference) {
    .chapter {
      animation: rise linear both;
      animation-timeline: view();
      animation-range: entry 0% cover 30%;
    }
    @keyframes rise {
      from { opacity: 0; transform: translateY(2rem); }
      to   { opacity: 1; transform: none; }
    }
  }
}
```

The rules that make this safe:

1. Animate `transform` and `opacity` only (`clip-path` for a wipe). Never `top`, `width`, `height`, `margin` or `box-shadow`.
2. The resting state in the base CSS is the finished state. Never set `opacity: 0` outside the `@supports` and `no-preference` block; with JavaScript off, an old browser or a stripped stylesheet the text must be there.
3. No JavaScript is needed for the basics. If a script adds a class on scroll, the class adds the *animation*, not the visibility, and it is a handful of lines using `IntersectionObserver`, loaded from the site itself.
4. Keep `animation-range` generous. A chapter must be fully on screen and still before the visitor has finished reading it.
5. Sticky elements need a parent taller than themselves and no `overflow: hidden` on any ancestor, or they will not stick.

## 4. Check it

Run the checker with the site's recorded tier and fix any blockers.

```
node tools/check.mjs --fixes
```

The checker applies the chosen tier's script and stylesheet budgets, requires a `prefers-reduced-motion: reduce` block wherever CSS animates, blocks rapid loops and still tests contrast, overflow and leftover sample text. Verify the following in a browser.

- Turn JavaScript off and reload: every chapter, heading and button is readable.
- Emulate `prefers-reduced-motion: reduce`: nothing moves, nothing is missing.
- Scroll slowly and quickly at 1440 and 390: no jump, no text half-hidden, no sticky element covering the action.
- A real phone on the live address after `deploy`, because a desktop preview cannot show scroll feel.

## 5. Stop at the budget

The story is for people who want to read it. If a beat needs an effect to be understood, rewrite the beat. If the whole page works equally well without the animation, that is the success case, and the animation is a seasoning. Record the chapters under `## Decisions` so the next session does not add a seventh.
