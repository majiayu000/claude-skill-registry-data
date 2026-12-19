---
name: ui-self-audit
description: Use before handing back, publishing or opening a PR for any visual change (a page, landing site, component, artifact, redesign, responsive fix), and whenever the user reports a spacing, alignment, centering, overlap, sizing or "doesn't fit my screen" problem. Also use when the user says "look at it yourself", "why do I have to point this out", "make it perfect", "aligned", "symmetrical" or sends a screenshot of a layout defect.
---

# UI self-audit

The user should never be the one to find a misaligned column, a cramped gap or
an oversized icon. Before any visual change goes back, assess the **whole page**,
in **every state**, at **the user's real screen**, by **measurement and by eye**,
write the list, then fix it in one pass.

## Why this exists

Real failure, one session: the user had to report, one screenshot at a time, a
cramped caption gap, uneven button gaps, text bleeding under a pinned element on
phone, a hero that overflowed their 1146×675 laptop, a check icon that ballooned
in the "Copied" state, each section splitting its columns at a different point,
and an off-centre FAQ and call to action. Every one was findable with a
screenshot and a ruler. The agent had checked only the part it touched, at two
widths, in the default state, by eye.

## The pass

1. **Inventory first.** List every section and component on the page, and every
   state each one has: hover, focus, active tab, copied, expanded, open, empty,
   loading, error, longest real text. Write it down; this list is the audit scope.
2. **Viewport matrix.** 1920×1080, 1440×900, 1280×720, a short laptop (1146×675
   or 1366×768), 768×1024, and phones under real mobile emulation (Pixel 7,
   iPhone 13). A narrow desktop window is not a phone: it hides overflow that
   makes a real phone lay the page out wider and zoom it out, which also breaks
   sticky elements. If the user sent a screenshot or named a device, add it:
   that is the screen that matters most.
3. **Measure.** Run the script (needs Playwright; serve the page locally first):

   ```bash
   node scripts/audit.mjs http://localhost:8000/ ./audit-out [dir-whose-node_modules-has-playwright]
   ```

   It prints, per viewport: console errors, sideways scroll, text cut by the
   first-screen fold, sections whose columns are off the shared page edges and
   not centred, and tap targets under 44px on phone. It saves full-page and
   first-screen shots with the page edges (red) and centre (blue) drawn on.
4. **Look.** Open every screenshot. Go section by section against the checklist
   below. Then drive every state from step 1 (click copy, expand, switch tabs,
   hover) and screenshot each one. Numbers do not replace looking; looking does
   not replace numbers.
5. **Write the assessment** as a list before touching code: what is wrong, where,
   at which size, and the one rule that fixes it.
6. **Fix at the source.** One shared grid, one spacing scale, one control-height
   set. Change the token or the shared rule, not one section at a time.
7. **Re-run steps 3 and 4.** Hand back only when the list is empty, and say what
   was checked and what was not (for example "animation not checked frame by
   frame").

## Checklist

| Area | Passes when |
|---|---|
| Edges | Every section starts and ends on the same left and right edges at every width |
| Columns | Every two-column section splits at the same point with the same gap; halves are equal unless the design says otherwise |
| Centring | Single-column blocks meant to be centred sit on the page centre line (within 2px) |
| Spacing | Gaps come from one scale (8px steps); equal siblings have equal gaps; section gaps are equal; a heading sits closer to its own text than to the block above |
| First screen | The hero fits the first screen on a short laptop, with equal space above and below; nothing important is cut by the fold |
| Controls | Buttons in a row share one height; icons have an explicit size in every state; labels never wrap or overflow |
| Phone | Page lays out exactly as wide as the screen under mobile emulation (no element, even a decorative canvas, overflows unclipped); no sideways scroll; tap targets at least 44px (Apple HIG; WCAG 2.5.8 minimum is 24px); nothing slides under a sticky or pinned element |
| States | Every state from the inventory looks as finished as the default one |
| Motion | Expanding or collapsing content animates instead of snapping; reduced-motion users get a still version |
| Meaning | Every illustration or 3D scene shows what the product does, not a generic shape |
| Console | No errors at any width |

## Rules

- **Measure every interactive element**, not just buttons. A "44px tap targets"
  claim made from measuring buttons alone missed 41px text links.
- **When a new ask conflicts with an earlier one** (an earlier "move it left" and
  a later "make it symmetrical"), say which one wins and why in the handback.
- **Assess, then fix.** Fixing the one item the user pointed at and handing back
  again is the failure this skill exists to stop.
- **Search for the convention** when unsure (spacing scale, tap target size, OG
  image size) and say what you found in one line.

## Red flags

| Thought | Reality |
|---|---|
| "I only changed this one section" | Shared rules move other sections. Audit the whole page. |
| "Looks fine at 1440" | The user's screen is rarely 1440. Test theirs. |
| "The default state is right" | The bug lives in the copied, expanded and hover states. |
| "It's roughly centred" | Measure it. 20px off-centre is visible. |
| "I'll fix what they reported" | Then they report the next one. Run the full pass. |
| "scrollTo shows the sticky part is fine" | `scrollTo` moves the page, not what the phone shows. Scroll with real touch gestures (CDP `Input.synthesizeScrollGesture`, `gestureSourceType: "touch"`) and compare against `visualViewport.offsetTop`. |
