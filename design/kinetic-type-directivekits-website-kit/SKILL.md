---
name: kinetic-type
description: "Craft skill: expressive, purposeful typography that carries a page with no photography. Fluid clamp() display scales, optical alignment, tight display tracking with a 55 to 70 character body measure, subtle word or line reveals and variable-font weight shifts, tabular figures for prices and dates, and none of the letter-by-letter bounce. Fires when the owner wants a type-led or poster-style page, has few photographs, or asks for 'big type'."
---

# Kinetic type

Type is the cheapest, fastest, most distinctive image a small site has. This skill makes it do the work of a hero photograph, and adds movement only where movement says something. Read `content/art-direction.md` for the chosen faces first; if it does not exist, run `art-direction`.

## 1. The scale

One modular scale, written as custom properties, fluid between phone and desktop:

```css
:root {
  --step-0: clamp(1.0625rem, 1rem + 0.3vw, 1.25rem);   /* body */
  --step-2: clamp(1.5rem, 1.2rem + 1.4vw, 2.25rem);
  --step-4: clamp(2.5rem, 1.6rem + 4vw, 5rem);
  --step-6: clamp(3.25rem, 1rem + 7.5vw, 6.5rem);      /* monumental display */
}
```

On the showcase and interactive tiers the hero headline is **monumental**: the display step reaches 5.5 to 6.5rem at 1440 (about 88 to 104px), not 3rem with a big margin. A headline that is merely "large" beside a full-width photograph reads as a template. Reach for the top of the range where the line is short (two to four words) and sit lower at 5.5rem where it runs to three lines. A type-only poster page with one line and nothing else may go beyond 6.5rem; say so in `content/art-direction.md`.

Rules that keep it honest:

- The display step is for one line per screen (the hero, maybe one pull line). Everything else is two or three steps down.
- Test the display line at 320px with the longest word on the page. If one word is wider than the viewport, lower the minimum or add `overflow-wrap: anywhere`; never let the page scroll sideways.
- Use `rem` for the floor and ceiling so a visitor's own text size still works. Use `vw` only in the middle of the `clamp()`.
- Headline, not headlines. A second giant line on the same screen turns the page into a shout.

## 2. Set it tight, set the body loose

- **Display**: `line-height: 0.92` to `1.02`, `letter-spacing: -0.03em` to `-0.05em` (tighter as the size rises; at 3rem and below stay near `-0.02em`), one weight, `text-wrap: balance`. Check descenders and ascenders do not collide between lines, and that the tight tracking has not fused letter pairs such as `rn` or `fi`.
- **Telemetry and metadata**: pair the monument with something quiet. Small labels, coordinates, model numbers, dates, prices and counts set at 0.75 to 0.875rem, `font-variant-numeric: tabular-nums lining-nums`, uppercase with `letter-spacing: 0.06em` to `0.1em`, in a muted ink that still holds 4.5:1. The contrast of enormous against tiny is the design; a middle-sized everything is the template. Never fake it with invented figures: every value comes from the brief.
- **Body**: `line-height: 1.5` to `1.65`, measure `max-width: 62ch` (anywhere from 55 to 70), `text-wrap: pretty`, no justified text.
- **Small caps and labels**: uppercase only for a few words, with `letter-spacing: 0.06em` to `0.1em`. Never a paragraph in capitals.
- **Optical alignment**: large type has side bearings that make it look indented. Pull it back with a small negative margin (`margin-left: -0.05em`) so the glyph edge meets the column edge. Use `hanging-punctuation: first` where supported and `text-indent` on quotes.
- Self-hosted WOFF2 subset only, under 40 KB for the display face; the body is the system stack unless art direction says otherwise. No font from another server, ever.

## 3. Figures and details

Anything a visitor compares, adds up or looks up uses tabular figures so columns line up:

```css
.prices, .hours, .spec, time { font-variant-numeric: tabular-nums lining-nums; }
```

Also: real curly quotes, en dashes in ranges (`9–5`), a non-breaking space between a number and its unit, and `font-variant-numeric: oldstyle-nums` only inside running prose in a serif that has them.

## 4. Movement that means something

Motion in type is for emphasis or arrival, once. Pick one idea for the whole site:

- **Line reveal** on the hero headline: each line rises 0.6em from beneath a mask (`clip-path: inset(0 0 0 0)` from `inset(100% 0 0 0)`) over 500–700 ms with a 60–80 ms stagger. Wrap the lines in spans in the HTML, split by you, not by a script.
- **Word emphasis**: one key word changes weight or colour as it enters view.
- **Variable-font weight**: `font-variation-settings: "wght"` or `font-weight` moves between two values on hover or on a scroll timeline. It needs a variable subset, so check the file stays under 40 KB; otherwise use two static weights and cross-fade.
- **Marquee**: only if the brief calls for a ticker, slow, and paused on hover and under reduced motion.

Never: letter-by-letter bouncing, typewriter reveals on body copy, text that spins, glitches or follows the cursor, stretched or compressed glyphs through `transform: scaleX()`, text below 4.5:1 contrast at any frame of an animation, or a headline unreadable until its animation ends.

The finished state is the default state. Gate every effect on `@media (prefers-reduced-motion: no-preference)` (see `motion-preferences`), animate `transform`, `opacity` and `clip-path` only, and make sure the headline is in the HTML as real text for search, screen readers and copy and paste. Split spans get `aria-hidden` per word only when you also provide an unsplit accessible name; otherwise leave the heading whole and animate its lines.

## 5. Check

```
node tools/check.mjs --fixes
```

Then capture the hero alone at 1440×900 and check the headline occupies a commanding share of the first screen (roughly a third of its height on a type-led page), that the telemetry line sits clearly smaller, and that nothing wraps into a one-word last line. Then at 1440 and 390, read the page aloud: does the hierarchy still work with the animation removed and the images missing? If the hero depends on a photograph arriving to make sense, the type has not done its job. Fix the top two flaws, run once more, and stop.
