---
name: reference-board
description: "Craft skill: before designing, gather three to five concrete references (sites, objects, print), ask for one the owner dislikes, break down why each works, turn that into structural rules without copying anyone's layout or assets, and record a compact content/references.md board. Fires before art-direction or concepts when the owner says 'I like how X looks', or when the brief has no visual direction."
---

# Reference board

Taste is easier to point at than to describe. This skill collects what the owner already responds to and turns it into rules a stylesheet can follow. It comes before `art-direction` and `concepts`, and its output feeds both. Read `content/brief.md` first; the business and primary action frame everything below.

Output: `content/references.md`, one screen. Private notes, never in `site/`.

## 1. Ask, in this order

One short message, not an interview:

1. "Two or three things you admire the look of. A website is fine, so is a shop front, a book cover, a menu, a poster, a pack of something you bought."
2. "One thing you cannot stand the look of, and what about it."
3. "Anyone in your trade whose website you would be happy to be compared to, or not."

Objects count for as much as sites. A tin of sardines tells you more about palette and type than another agency homepage. If they have nothing, offer three contrasting directions in words ("a printed menu", "a trade catalogue", "a gallery wall label") and ask which feels nearest; do not invent their taste for them.

Aim for three to five in total, including the one they dislike. With a browser, open each site and look; otherwise ask them to read back what they see. Never guess at a page you cannot open.

## 2. Take each one apart

For each reference, write six lines, each an observation you can see and measure, not a feeling:

- **Type**: faces by category, the size jump from body to heading (say 18px to 96px), case, tracking.
- **Space**: how much of the first screen is empty; margin around the main block; gap between sections.
- **Colour**: temperature (warm, cool, neutral), how many colours are in use, where the one loud one lives.
- **Rhythm**: what repeats, what breaks, how dense the dense parts are.
- **Image**: crop, ratio, subject distance, whether it is the hero or support.
- **Motion**: none, one thing, or everywhere. Restraint is a finding.
- **Light and material** (showcase and interactive tiers): where the light comes from, and what the surface is made of: brushed metal, matte paper with tooth, lacquer, felt, glass at a distance. Note the surface tones (how many, how far apart), whether raised things carry a highlight along the top edge or a soft shadow beneath, and how the photograph is graded and where it meets the type (scrim, vignette, or paper). A reference with no answer here is a flat one; say so.

Then one line, **Why it works**, in terms of the business it serves. Then one line, **What not to take**.

The disliked reference gets the same treatment, ending with **What to avoid**, which goes straight onto the banned list in `art-direction`.

## 3. Steal structure, not surface

Turn observations into rules the owner's page can follow without resembling the source:

- Good: "Headings ten times the size of the body, set tight, one per screen." "Photograph fills the full width and the headline sits on paper below it, not over it." "Only one colour besides ink and paper, used on the action alone."
- Good, for light and material: "One warm light from top left; raised surfaces a shade lighter with a pale line along the top edge." "Photographs share one grade and bleed off the page edge; the headline sits on a gradient from the left, not a flat sheet." "Controls look like machined parts, not form fields."
- Prefer references that are lit and made of something (a product shot, a record sleeve, a tool, a printed card) over references that are only layouts. If every reference is a flat wireframe-style site, ask for one object that has real materiality.
- Not allowed: copying a layout section for section, reusing a logo, lifted photographs, lifted text, a recognisable illustration style from a living artist. If a rule only makes sense with the source beside it, it is a copy; restate it.

Keep the set to five to eight rules. When two references pull in opposite directions, say so and let the owner choose, or note which rule wins for this business and why.

## 4. The board

Write `content/references.md`:

```
# Reference board

1. <name or description> - <url or "object">
   Works because: <one line>
   Take: <structural rule>
   Leave: <what not to take>
...
Dislike: <name> - avoid: <one line>

## Rules we are taking
- <rule>
## Banned from this site
- <rule>
```

Read it back in three or four plain sentences and ask whether it sounds like them. Fix and wait for a yes.

Then hand on to `art-direction` with the rules as input. Under `## Decisions` in the brief, add `References: content/references.md, agreed <date>`.
