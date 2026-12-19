---
name: designing-with-type
description: "How to set the titles and captions of a 9:16 reel so they read at a glance on a phone, from ideas in James Craig and Irene Korol Scala's Designing with Type: a face chosen for its job, two faces that clearly differ or one family, one word that clearly leads, big letters tight and small capitals open, the lines of a title stacked as one block, short lines broken where the phrase breaks, and words on a calm part of the picture or a plain panel. Use when you choose or change fonts, titles or captions, their sizes, spacing or line breaks, when words are hard to read over the picture, or when studio_judge has a type sense note."
---

# Designing with Type: words people read at a glance on a phone

The ideas come from James Craig and Irene Korol Scala, Designing with Type (5th ed.), put in our own words and fitted to the big titles and captions of 9:16 reels of one person talking to the camera. We kept the rules that change a choice you make in Studio (the faces, their sizes, the space between letters and lines, where a line breaks, where words stand on the picture) and left out what belongs to print: metal type, inks and paper, proofs, the grid of a page. The book's own advice holds here too: learn the conventions first, then break one on purpose. What the print numbers become on a 1080 x 1920 frame, and why: [on-a-phone.md](on-a-phone.md). The fonts Studio has, its pairs and why each works: `skills/aigent-studio/topics/font-pairing.md`.

Studio measures the ones it keeps the data for by itself (kit/type-sense). What it finds comes back from `studio_judge` as a note with id `type sense`: warnings, never flags. Nothing waits on them, and the person never hears these names. Two more books check the same words in that note: one thing leads each moment ([typography-principle](../typography-principle/SKILL.md), [visual-design](../visual-design/SKILL.md)), and the colours of the words keep one key colour and one accent, with none that almost match ([visual-design](../visual-design/SKILL.md)).

## Decide first

1. **What the words are for.** A title stops the thumb and says the point in one look, like a road sign read in passing. A caption carries the line while they speak. Neither is a page to read.
2. **Who reads, and how.** A phone held close, often with the sound off, read in about a second while the picture moves.
3. **How much.** A few words in big letters. Anything longer belongs in what they say, not on screen.

Good type does not call attention to itself: it carries the message. Choose a face, a size and a place for what this video says to this viewer, then check that it reads.

## The rules

| Rule | Why | Checked by |
| --- | --- | --- |
| Choose each face for its job: heavy display letters for the big word, a plain open sans for the words people read, a script, brush or italic for one accent word. | A face speaks before its words are read. Condensed, ornate or display letters set small close up and slow the reader. | `type sense` role (a face set for a job its library entry does not list). |
| Choose a face for the feeling too: heavy sans reads forceful and modern, a slab strong, a classic serif calm and formal, a script personal. Set the key word in two or three faces and keep the one that fits. | Most people agree on which face fits a word once they see the choices side by side. | None. Studio picks a pair by what is said and the kind of video (kit/font-pairs.mjs). |
| Pair by family or by contrast: one family in two weights or with its italic, or two faces that clearly differ. Never two faces that almost match. | Two near twins from different families look like a mistake, not a choice; a clear difference looks chosen. | `type sense` near twins (two families that differ in none of weight, width, slant and edge). |
| The accent word differs from the big word in at least two of weight, width, slant and edge. | The accent stands 60 to 100 percent as tall as the big word, so size cannot tell them apart; the letters must. | `type sense` close accent. |
| Two fonts and one accent for the whole reel. | Every face is a voice. More than that is a crowd, and the reel loses its one look. | `type sense` too many faces. Studio's draft holds to it as well (kit/rules.cjs fontRules). |
| Script, brush and ornate faces for one to three words, and a word people know at once. | Ornate letters are read slowly; a long or unfamiliar word in them may not be read at all. | None. Studio only ever sets a script or brush as the accent word. |
| One word leads: the big word clearly bigger than the rest (a word next to it at two thirds of its height or less), or in another colour. Change one or two things for emphasis, not all of them. | A step too small reads as a mistake, and the eye does not know where to start. | `type sense` flat title (a word in the big word's colour at two thirds to nine tenths of its height). |
| A title is not a caption: its big word at least one and a half times as tall as the captions. | Size is what tells a title from a caption at a glance. | `type sense` small title. |
| Stress one or two words. Emphasis everywhere is none. | Too many stressed words cancel each other and confuse the reader. | None. Studio's key words keep it to the few that matter. |
| Capitals for short hooks; mixed case for anything longer. | Lowercase words have more distinct outlines, so they read faster. A long line of capitals reads slowly. | Nearest: `type sense` long line. |
| Big letters tight, small capitals open, lowercase never spread: the big word at its font's own spacing or a little tighter (to about -0.03 em); a small line in capitals opened to about 0.1 to 0.2 em. | At big sizes every gap shows and loosens the word's shape, and on a 1080 px wide frame spread letters have to shrink to fit. Small capitals at their own spacing run together. Spread lowercase falls apart into letters. | `type sense` tight letters, open letters, tight small caps. |
| Space by eye: round letters next to round ones need less room than straight next to straight, and big capitals need some pairs closed up (AV, To, LT). | Mechanically even spacing looks uneven, most of all in big capitals. | None. Studio draws each font with the kerning it comes with. |
| Stack the lines of a title as one block: capitals close, lowercase with room for the letters that reach up and down. | Lines too far apart scatter and stop reading as one title; too close, the letters of one reach into the next. | `type sense` loose lines, crowded lines. Letters that touch are the text check's (the storyboard waits on those). |
| Keep lines short: a line of big letters holds about four words or 18 characters; any line, captions too, six words or 28 characters. | On a phone a line is read in a glance while they talk, and the frame is 1080 px wide: a long line fits only by getting small. | `type sense` long line. |
| Break a line where the phrase breaks, never with one small word left hanging, and give the lines a good shape (no long line over a very short one). | A line that splits a phrase is read twice; a ragged, stepped shape looks careless. | None for titles. Studio breaks captions where they pause or a thought ends (kit/caption-breaks.cjs). |
| Flush left or one line for most titles; centred for a short stack with room round it. | The eye finds where each line starts without hunting. Centred lines read slower, so only a few of them. | None. |
| Look at punctuation in big type: quote marks, dashes and full stops show at that size. Set a big quote mark bigger on purpose, or smaller to balance. | At display size a stray mark leaves a hole or pulls the eye. | None. |
| Words go on a calm part of the picture: sky, a wall, a shirt. Where the picture behind runs from light to dark, no colour reads: put them on a plain panel, darken the picture behind them, or move them. | A busy ground breaks letters up whatever their colour. | `type sense` hard to read (a moment still under 3:1 after Studio darkened the picture there). |
| On busy footage, heavier and bigger letters in a sturdy sans; keep thin strokes and fine serifs for calm, even pictures. | Hairlines and fine serifs vanish on a busy or moving picture, and the app's squeeze eats them. | `type sense` hard to read names a light face when one is in use. |
| Light words on a dark picture a little bigger, bolder and more open. | Light letters on dark look thinner than dark ones on light. | None. |
| Colour pulls the eye hardest: one coloured word among plain ones leads. Never two colours of the same lightness side by side, nor red against green. | Colour sets the order and the mood; two colours of equal lightness blur at a glance. | `type sense` same lightness (two touching words of a title of about one lightness) and many colours; the colours of a reel in full: [visual-design](../visual-design/SKILL.md). |
| Look at it at phone size before you show it: squint, and the big word should still win. | The storyboard on a big screen hides what a phone shows. | None. Read the storyboard as small as a phone shows it. |

## A type sense note

- Read its `what` and `fix`, and fix it in your next draft when that makes the words read better: one word clearly leads, the lines of a title stand as one block, a long line is broken where the phrase breaks, the words move to a calm part of the picture.
- What the person asked for, or a reference they copy, wins: a face, a size or a layout they picked stays, and so does the note.
- Tell them what they will see, never a rule: "the big word now stands alone on its line", "the caption sits on the wall now, where it reads".

## Gate rules

```gates
@score {"threshold":7,"rules":{"title-hierarchy":{"weight":3,"must":true},"pair-contrast":{"weight":2,"must":true}}}
title-hierarchy | role | type-sense | Resize or space the title roles so the main word reads first. | Display and reading faces serve different jobs at phone size.
pair-contrast | reel | type-sense:near twins,close accent,role | Re-pair the faces by weight, width, posture or texture. | A deliberate contrast distinguishes reading text from display type.
```

A short cursive accent can give a secondary word its own voice. Search `studio_effect_index` for `script-accent` and compare the connected strokes, word height and placement with the reference’s timed title runs. Confirm an OCR guess on its frame. An explicit title word font applies the chosen face only to that word.
