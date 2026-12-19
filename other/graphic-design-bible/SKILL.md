---
name: graphic-design-bible
description: "How to give a 9:16 talking-head reel a look on purpose, from ideas in Theo Inglis's The Graphic Design Bible: the look follows what the reel is for, stopping power in the first second, the title as the picture, one system of faces, colours and layout through a reel and a series, colours and signs read by what they mean to the viewer, legibility broken only on purpose, and ten named looks from design history (Swiss grid, Bauhaus primaries, Constructivist, protest placard, statement bar, film poster, editorial cover, mid-century pop, vernacular sign, retro digital), each mapped to fonts, colours and title effects Studio can draw. Use when you choose or change the look of a reel, when the person asks for a style by name or by era (Swiss, retro, like a poster, like a magazine), when you set fonts, colours and layout together, or when you keep a series of reels alike."
---

# The Graphic Design Bible: a look on purpose

The ideas come from Theo Inglis, The Graphic Design Bible (its history, theory, practice, typography and mediums chapters), put in our own words and fitted to 9:16 reels of one person talking to the camera. We kept what changes the look of a reel: the styles and movements of design history as looks you can pick by name, and the reasons they work. We left out the history of studios and people, logos and brand manuals, print, book and album covers as objects, packaging, signage, the web and the canon.

Three other skills already hold the rules this book shares, and this one points there instead of saying them twice: faces, sizes, spacing and line length in [designing-with-type](../designing-with-type/SKILL.md), the feeling of a face in [typography-principle](../typography-principle/SKILL.md), and composition, room and colour in [visual-design](../visual-design/SKILL.md).

The named looks are in [looks.md](looks.md): each one with when to use it, its type, colour and layout on a 1080 x 1920 frame, what Studio sets, why it works and what to avoid. No look here is checked as a whole, because Studio does not keep which one you picked; what drifts inside a reel (more faces, more colours, two that almost match) comes back from `studio_judge` in the `type sense` note, as warnings, never flags.

## Decide first

1. **What the reel is for.** To inform, to sell, to teach, to take a stand, to entertain. The look follows from it; a style picked first and fitted after says nothing.
2. **What it must say in the first second.** One word or one picture that stops a scrolling thumb, the way a poster has to reach someone walking past.
3. **One look, by name or none.** Pick a named look that fits the job and the feeling, say in one line why it fits, and keep it through the reel. What the person asked for, a reference they copy, or their saved style wins over any named look.

## The rules

| Rule | Why | Checked by |
| --- | --- | --- |
| The look follows the brief: start from what the reel is for and who watches it, then pick type and colour. Clarity can be the whole idea. | Every brief has many good answers. A borrowed style that fits nothing reads as decoration, and copying a mood board waters down your own voice. | None. |
| Stopping power first: one dominant word or picture and one to three words on screen in the first second, then the rest. | A reel is a poster in a feed: it has to grab, hold and plant one idea in the time a thumb takes to move. | The words of the hook: `hook word` in script sense ([cashvertising](../cashvertising/SKILL.md)). The opening of the cut: `edit sense` late start and warm-up. |
| Make the title the picture: one huge word, cropped by the frame or by the head, can carry a moment on its own. Let it sit behind the head for depth, the head always in front. | Type that is also the image is read and seen in one look, like a magazine masthead behind the cover star. | Words on the face: the face check. A word on the head goes behind it or moves (HEAD IN FRONT, kit/head-front.cjs). |
| One system through the reel and through a series: the faces and colours of [typography-principle](../typography-principle/SKILL.md) and the one style of [visual-design](../visual-design/SKILL.md), and one layout as well. Change the picture or a ground colour, never the system. | A channel is known by its system before a word is read, the way a brand is known by its colours, type and layout. | In one reel: `type sense` too many faces, near colours and many colours. Across reels: a saved style (studio_save_style). |
| A colour means what the viewer has learned it means: red is danger or stop in one place and luck in another, green reads as nature and money. Check who watches before you lean on a colour or a symbol, and never use green and nature to dress up a claim that is not true. | Colours and signs are learned codes, not laws, and a code read the wrong way says the wrong thing. | None. |
| Never let red against green alone carry a difference: about one man in twelve cannot tell them apart. Set the two apart in light and dark too. | Light and dark is read by everyone; hue is not. | `type sense` same lightness, as [visual-design](../visual-design/SKILL.md) says. |
| A familiar sign says it at once: a heart, a skull, an arrow or a tick beside the word, then a twist if there is one. | A cliché is a shortcut everyone reads in a second; the twist is what makes it stick. | None. Script sense gives a word with a known symbol one small icon (the `symbol` kind of line). |
| Display faces only for a few big words, a text face for what people read; a fashion serif only big. | Display faces trade reading for character, and the hairlines of a high-contrast serif vanish small on a squeezed phone video. | `type sense` role and hard to read ([designing-with-type](../designing-with-type/SKILL.md)). |
| Break legibility only on purpose, and keep the key word readable. | A word that is hard to read makes people look longer, but only while the word that matters still reads. | `type sense` hard to read. Letters that run together: Studio's blob check, before the storyboard. |
| Wit beats shouting: a visual pun, a missing letter in another colour, a two-in-one picture, as long as it lands in under two seconds. | Getting the joke is the reward, and it is remembered; a joke nobody gets in time is a gimmick. | None. |
| Room focuses: a small title in a big empty frame can say more than a full one. | Empty space is what makes the one thing in it stand out; see [visual-design](../visual-design/SKILL.md) for the rest. | None. |
| Retro and pastiche set a tone in a second: borrow an era's colours and letters knowingly, and make it your own, never a copy of one work. | An era's colours and faces are a code people read at a glance; a copy is somebody else's work. | None. |
| Respect other scripts and cultures: no font that fakes another writing system, no stereotype in a picture, and a face that has every letter the captions need. | Type borrowed for the way it looks says something about the people it came from, and a missing letter shows as an empty box. | None. |

## The named looks

Each one is a set of choices Studio can already make: a font pair or faces from its library (kit/fonts/faces.json), the colours of the title roles (the big word, the words you read, an accent), title entrances and effects, a finish and where the words stand. The details, and what Studio sets for each, are in [looks.md](looks.md).

| Look | From | When | Type and colour |
| --- | --- | --- | --- |
| `swiss-grid` | Swiss and International style, the New Typography | Explainers, data, software, a calm expert | One plain sans in two weights, flush left; white with one red word on a black-and-white picture |
| `bauhaus-primaries` | The Bauhaus | How it is built, teaching in steps, a modern product | A heavy geometric sans, off-centre; yellow and red, blue only as a ground |
| `constructivist` | Constructivism and Suprematism | A call to act, a strong opinion, a launch | Heavy condensed capitals on a diagonal; red on black and white |
| `protest-placard` | Protest and activist posters | A stand, a myth busted, a number that shocks | Stacked condensed capitals with a marker word; yellow, white and red |
| `statement-bar` | Text art and the direct address of posters | A one-line truth they will share | Bold italic sans in white on a red block, over a black-and-white picture |
| `film-poster` | Film titles and the big-type book cover | A story told slowly, travel, a reveal | Tall even capitals and one serif italic word; white with an orange word, a teal grade |
| `editorial-cover` | Magazine covers and fashion type | Fashion, beauty, homes, a premium product | A high-contrast serif masthead behind the head; cream and white |
| `mid-century-pop` | Mid-century modern and illustrated pop | Playful explainers, kids, pets, a friendly brand | Wide heavy letters with a hand-drawn word; orange and white |
| `vernacular-sign` | Painted shop signs and wood-type posters | Food, coffee, a local shop, anything with a past | A fat slab with a flowing script; red-orange and yellow |
| `retro-digital` | Early computer type and pixel fonts | Tech, code, AI, games | Wide square techno capitals that type themselves; amber on a scan-line picture |

## The look rules every named look keeps

- **No lime unless they ask.** A look that history paints in neon green (a terminal, a rave flyer) takes amber or white here. A colour the person said they do not want is never offered again (kit/studio/color-taste.mjs).
- **No outline and no glow on letters** unless a reel they copy has one: a look from an era of outlined or glowing type gets its punch from colour, size and weight instead ([font-pairing.md](../../skills/aigent-studio/topics/font-pairing.md), Clean letters).
- **The head stays in front.** A big word or a panel at the top sits behind the head, never across the face, and nothing covers the face from the eyebrows to the chin.
- **Two fonts and one accent, one key colour and one accent colour on the words.** A movement with more (three primaries, a rainbow) keeps two hues on the words; a third colour can be the ground of a graphic or a card.
- **What the person asked for wins**, and so does a reference they copy or their saved style.

## How to use one in Studio

1. Pick it by what the reel is for and how it should feel, and tell the person in one line, for example: "A Swiss grid: one plain face, a red word on black and white, everything lined up on the left, so the numbers read first."
2. Set it as its "Studio sets" line in [looks.md](looks.md) says: `studio_set_selections` with `fontPair` or `fontRoles` and the `picks`, the colour of each title with `set_word_edits` (`color` on a title for its big word, `words` for another word's colour), the look's colours in the `color` field of the graphics you place, and the plan's line treatments (`titleBuild`, `titleStyle`, `effect`) in `studio_plan_video`. A reference they copy keeps its own colours (`studio_color_pick`). On the command line the colours are `npm run reel -- --title-colors <key>,<small>[,<accent>]`.
3. Keep it through the reel. When the `type sense` note says more faces or more colours crept in, bring them back to the look's.

## Looks Studio does not draw

Psychedelic lettering that fills a shape, a ransom note of cut-out letters, op-art stripes that seem to move, inflated or chrome 3D letters, neon outlines and halftone collage need things Studio does not draw, or break its rules (more than two fonts and one accent, outlines and glows). Do not promise them. Offer the nearest named look instead: `protest-placard` for the raw energy of a ransom note, `mid-century-pop` for the colour of psychedelia, `retro-digital` for neon. If the person still wants one, put it on the build list ([styles.md](../../skills/aigent-studio/topics/styles.md), What a reference does and Studio cannot).

## Gate rules

```gates
@score {"threshold":7,"rules":{"poster-lead":{"weight":3,"must":true},"colour-system":{"weight":2,"must":true}}}
poster-lead | beat | type-sense:two leads,small title | Resize or stagger competing elements around one dominant word or picture. | One dominant image or word gives the frame stopping power.
colour-system | reel | type-sense:many colours,same lightness,near colours | Re-pair the colour roles by lightness within the chosen palette. | Consistent colours make the look recognizable.
```
