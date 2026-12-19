---
name: typography-principle
description: "How type speaks for the line on a 9:16 reel, from ideas in Majid Nawaz's Typography Principle: a face that carries the feeling of the line, letters that hold up small and squeezed on a phone, one order on every frame (two or three sizes and one lead), short centred lines with room round the key word, colour on the key word only, the same faces and colours through a series, and emphasis that never fakes urgency. Use when you choose fonts for the mood of a video, set a title against its captions, decide what leads a moment, keep a series of reels alike, or when studio_judge has a type sense note about two leads or colours."
---

# Typography Principle: type is the voice of the line

The ideas come from Majid Nawaz, Typography Principle, put in our own words and fitted to the titles and captions of 9:16 reels of one person talking to the camera. The book covers type from the parts of a letter and its history to branding, print, screens, other languages and ethics. We kept what changes a choice you make in Studio and left out the history of the faces, the lists of classes, font files and licences, print, and most of what concerns long text.

Where this book says what Designing with Type says, this skill points there for the numbers and the checks instead of saying it twice: [designing-with-type](../designing-with-type/SKILL.md). The book's own numbers are for reading text, lines of 45 to 75 characters and line spacing of 120 to 145 percent; a reel's lines are read at a glance, so they are far shorter and its big words stack closer, and [on-a-phone.md](../designing-with-type/on-a-phone.md) has the numbers Studio uses. Colour, composition and the path of the eye are in [visual-design](../visual-design/SKILL.md).

Studio measures what it keeps the data for by itself, beside the Designing with Type checks (kit/type-sense). What it finds comes back from `studio_judge` in the note with id `type sense`: warnings, never flags. Nothing waits on them, and the person never hears these names.

## Decide first

1. **What the line should feel like.** Type is the tone of voice of the words on screen: size, weight and spacing do what pitch, loudness and pauses do in speech. Name the feeling before you pick a face.
2. **Who reads it, and how.** A phone at arm's length, often with the sound off, a glance while the picture moves. Clear letters first, style second.
3. **The order.** What is read first, what second, and what can wait. Two or three levels on a frame, and one thing in front.

## The rules

| Rule | Why | Checked by |
| --- | --- | --- |
| Pick the face by the feeling of the line: rounded letters read friendly, sharp and angular ones firm or technical, thin ones with high contrast elegant, heavy bold ones strong or urgent, a slab sure of itself. | A face is heard before its words are read. A face whose feeling fights the message makes the message less believable. | None. Studio picks a pair by what is said and the kind of video (kit/font-pairs.mjs), as Designing with Type's rule on a face's feeling asks. |
| Let the class of a face hint at its job: a bold slab, geometric or plain grotesque sans for the hook; a script or a display face for one short accent word; a clear sans for anything people read. | Display and script faces trade ease of reading for character. In a running caption that costs every word. | `type sense` role (a face set for a job it is not drawn for). Studio only ever sets a script or brush as the accent (kit/rules.cjs fontRules). |
| Letters that hold up on a phone: a big x-height and open shapes for small words, no hairline strokes or very high contrast at caption size, a condensed bold sans for big words in a narrow frame. | A squeezed, moving picture fills small holes and drops thin strokes. A big x-height keeps small words clear, and condensed letters let a word stay big inside 1080 px. | `type sense` hard to read names a light face when one is in use. |
| Clear letters and easy lines are two things: every letter must be told apart (I, l and 1; open holes), and the line must read easily (its length, its spacing, its contrast). | One does not give the other: a clear face set tight, long or faint still reads badly. | The line, spacing and contrast checks of Designing with Type: `type sense` long line, tight letters, open letters, loose lines, crowded lines, hard to read. |
| One family in two or three weights, or two faces that clearly differ, and no more than two: a bold display face for the hook and a clean sans for the rest. | Each face is a voice. One family keeps one voice with many levels; more faces turn a reel into a crowd. | `type sense` too many faces and near twins. |
| Two or three levels on a frame: the hook big, a supporting line in the middle, the caption small, each level clearly apart from the next. | With more levels nothing reads as second; with levels too close the steps look like mistakes. | `type sense` flat title and small title. Studio's titles use two or three sizes. |
| One thing leads each moment: one title or one graphic in front, and everything else clearly smaller or gone. | The eye has about a second. Two leads split it, and it settles on neither. | `type sense` two leads (a title and a graphic, or two titles, up together with big words a small step apart). |
| Contrast first: light letters on a dark picture or dark ones on light, and a plain panel, a soft dark patch or a shadow where the picture is busy. | Words that do not stand off the picture are not read, however good the face. | `type sense` hard to read. Studio darkens the picture behind words that read under 3:1, or gives them a soft dark patch, by itself (kit/caption-contrast.cjs). |
| Colour on the key word or the ask only, and the rest plain. | A colour picks one word out only while the words round it stay plain. | Nearest: `type sense` many colours (more colours with a hue than a key colour and one accent). How many words wear the colour: None, because Studio colours the big words of a title, which lead by size as well. |
| Centre only short lines, and keep one alignment on a screen. | Centred lines make the eye hunt for where each line starts, and two alignments at once look careless. | None. Short lines: `type sense` long line. |
| Space is part of the type: room round the key word, the same margins through the reel, and every word inside the part of the frame the app does not cover. | Crowding takes the punch out of a word, and room gives it back. | The app's bars and buttons: Studio's layout pass keeps words out of them, and verify fails a reel with one there (kit/safe-areas). Words on words: the text check. Room round a word: None. |
| Stack big words close, fit the big pairs of letters by eye and open small capitals a little. | Big type shows every uneven gap, and small capitals at their own spacing run together. | `type sense` loose lines, crowded lines, tight letters, open letters, tight small caps. |
| The same faces, weights and colours in every reel of a series. | People know a channel by its type before they read a word of it. | In one reel: `type sense` too many faces and near colours. Across reels: a saved style (studio_save_style) keeps them. |
| Treat captions like the words of an app: the word to act on stands out, a scrim or a shadow keeps them readable over any picture, and only the key message moves. | People scan a screen, and an ask they cannot find is not followed. | None. Studio's end card carries the ask (kit/end-card.cjs). |
| One bold move in a reel, if any (a clash of sizes, a word that builds), tied to what the line means, with the key word still readable and still in front. | A move with a reason is remembered. Moves everywhere confuse, and a word nobody can read says nothing. | None. |
| Captions in another language need room: longer lines, more space between lines for some scripts, and the same weight and size in every version. | A translation often runs longer, and some scripts need more height to read. | `type sense` long line counts every line, in any language. |
| No fake urgency: bold, colour and distortion only where the line earns them, and captions everyone can read. | Emphasis used to pressure people costs their trust, and captions some cannot read shut them out. | None. |
| Look at it on a phone, at arm's length, before you show it. | A storyboard on a big screen hides what a phone shows. | None. Read the storyboard as small as a phone shows it. |

## A type sense note

Act on it as [Designing with Type](../designing-with-type/SKILL.md) says under "A type sense note": read its `what` and `fix`, fix it in your next draft when that makes the words read better, and let what the person asked for, or a reference they copy, win. For two leads, bring the second thing in after the first has gone, or set it clearly smaller. Tell them what they will see ("the label now comes in after the title"), never a rule.

## Gate rules

```gates
@score {"threshold":7,"rules":{"voice-by-role":{"weight":3,"must":true},"consistent-pair":{"weight":2,"must":true}}}
voice-by-role | role | type-sense:flat title,small title,role,two leads | Resize each role for a clear order of reading. | A consistent hierarchy gives each line a voice.
consistent-pair | reel | type-sense:too many faces,near twins | Re-pair the roles so the same voices recur. | Consistent faces connect the individual lines.
```

A short cursive accent can give a secondary word its own voice. Search `studio_effect_index` for `script-accent` and compare the connected strokes, word height and placement with the reference’s timed title runs. Confirm an OCR guess on its frame. An explicit title word font applies the chosen face only to that word.
