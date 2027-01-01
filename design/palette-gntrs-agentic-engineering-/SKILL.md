---
name: palette
description: One brand color in, a set of ui color tokens out, light and dark. The page, the type, the button with its states, a selected state, a focus ring and an error color, each pair that carries text solved and then checked. A proposal for the user to pick from. Invoke on "/palette <hex>", "build a palette", "what goes with this color", "i only have one color", "the colors look half done".
---

# palette

one brand color in, the colors a ui needs out. a handful of swatches is half a design: it says which colors exist and nothing about which one the page is, which one the type is set in, what a button looks like pressed, or whether any two of them can be read together. this works that out and checks it.

a brand that already names its colors wins. this is for when the user has one color. it does not replace `design`'s way of finding a look, it feeds it: the output is a proposal the user picks from on a real screen.

## run it

```
node ~/.claude/skills/palette/palette.mjs '#00B2A9'
node ~/.claude/skills/palette/palette.mjs '#00B2A9' --tinted
node ~/.claude/skills/palette/palette.mjs '#00B2A9' --css
node ~/.claude/skills/palette/palette.mjs '#00B2A9' --json
node ~/.claude/skills/palette/palette.mjs '#00B2A9' --series 4
```

it prints every token for a light page and a dark one, how many checks passed for each, and a note wherever it had to move something. `--css` prints custom properties, with the dark set under both the system setting and a `data-theme="dark"` hook. `--json` prints the same with every measurement. it exits 1 if a check fails. node only, no install.

two directions:

- **ink,** the default. a white page, near black type, grays with no color in them. the brand shows only where it means something.
- **`--tinted`.** the same, with a trace of the brand's hue in the page and the grays. a trace: it is capped low enough that nobody would call the page colored.

## the tokens

| token | what it is for |
|---|---|
| `ground` | the page |
| `surface` | a card or a panel. on a dark page it is lighter than the ground, that is how depth reads there |
| `ink` | type |
| `ink-muted` | secondary type |
| `hairline` | a rule between rows, the edge of a quiet control. ink at low alpha, so it works on any surface |
| `brand` | the color they gave, untouched. the logo, a large shape |
| `accent` | the primary button, a chart of one series. the brand itself, except in the few cases below |
| `accent-ink` | the label on the accent |
| `accent-hover`, `accent-pressed` | the accent's states |
| `accent-edge` | a one pixel edge for a shape in the accent with no label on it: a bar, a switch, a swatch. the accent's own color, taken darker until it is seen where the accent is too pale. never a gray box. a button with a label needs no edge |
| `accent-text` | the brand's color as type: a link, the label of a selected item |
| `accent-soft` | the quiet fill behind a selected row or a note |
| `focus` | the focus ring, drawn 2 px off the control with the page showing between. the brand's color as type, or ink when the brand is close to red. a ring drawn inside the accent uses `accent-ink` |
| `error`, `error-soft` | an error message, the border of a bad field, and the fill behind it |

rules that come with them:

- one accent, on the background of one primary action per view. not on several controls at once.
- a color that marks something as pressable is not used on text that is not.
- an error is never told by color alone: it carries the word or an icon.

## what it does to the color

it works in oklch, a color space where equal steps of lightness look equal. darkening there does not turn a yellow to olive or a blue to purple, which is what happens in hsb and hsl.

- **the accent is the brand, as given.** most colors stay exactly what the user gave. four cases move it, each with a note that says from what to what, and `brand` still holds the original:
  - a red, a pink, a mid blue or a purple where white falls a little short of 4.5 to 1. shipped products put white on those, so the accent is darkened a little until white reads. a second measure of legibility, apca, decides which colors these are: white has to lead the dark label by 20 points.
  - a dark brand on a dark page, lifted until it is seen.
  - a brand so dark or so pale that it would pass for the type.
  - a brand with no room for a hover and a pressed state the eye can see. it gives way by a step or two.
- **the label** is white where white reads at 4.5 to 1, else dark. a teal, a green, an orange, a coral, a sky or a yellow gets a dark label and keeps its exact color, because white on those would need a different color.
- **hover and pressed** step away from the page, darker on a light page and lighter on a dark one, unless that would cost the label its contrast or hide the button. then they go the other way. each step is one the eye can see.
- **type in the brand's color** is walked toward the ink until it reads on the page, the surface, the soft fill and the fill of a bad field, and until it cannot be mistaken for secondary type. a yellow turns toward orange on the way down, the way real ramps do. the same turn is applied to its pressed state, its edge and its chart color.
- **error** is one fixed red, whatever the brand is. two cases get a note:
  - the brand is itself a red, a coral, a pink or an orange. color cannot tell the two apart, so the error is set darker and the focus ring becomes ink.
  - the brand's soft fill lands on the pale pink of a bad field, which happens with muted colors of any hue.
  
  in both, a bad field keeps the plain fill, so it does not look disabled, and the error is shown with its border, an icon and the word.
- **dark** is solved against its own page, not the light set flipped. a brand that already works on both keeps the same accent in both.

## what is checked

35 checks per page, light and dark. 19 of them are every pair that carries text: `ink`, `ink-muted`, `accent-text` and `error`, each on `ground`, `surface`, `accent-soft` and `error-soft`, so a caption in a selected row and a placeholder in a bad field count too, and the label on the accent and on both its states. `ink` needs 7 to 1, the rest 4.5. the other 16: the accent's edge at 3 against the page, hover and pressed each a visible step and never fading into the page, the focus ring at 3 against the page and told from the accent, the brand's color as type told apart from secondary type, the accent told apart from the type, the soft fill kept quiet, the hairline seen, the error told apart from the brand's color as type and its fill from the soft fill, and the brand's color keeping its color once darkened.

the checks are able to fail, and that is tested: the self test breaks the engine 14 ways on purpose and each time the matching check has to turn red. then it runs every check on random colors and on an even grid across all of them. `PALETTE_SWEEP=20000 node ~/.claude/skills/palette/palette.mjs --self-test` runs the long sweep.

what that shows: on every color tried, a few million checks, every pair measured reads and every control measured is seen. a color that slips through fails its check out loud and the script exits 1. it does not prove the user will like it. that is decided by eye, on a real screen of their product.

## what it refuses

a gray, a black, a white, or a color so close to one that there is nothing to build from. it says how much color it measured and how much it needs. pick a color.

## chart colors

`--series N` adds N colors for a chart, 1 to 6: the brand's hue stepped around the wheel by the golden angle, 137.5 degrees, all at one lightness so no series outweighs another. a yellow at that lightness is drawn as an amber. stepping by that angle is a known way to keep a handful of categories apart, and it is the one place the golden ratio does real work here. a red is never placed beside a green, and two colors that come out alike are not both kept. past six, colors start to look alike: use labels, not more colors.

a chart with two or three series is better served by the accent and a gray.

## the golden ratio method

`--reel` prints the four colors of the golden ratio color method as it is usually shown: the main color, an accent with the hue turned back 137.5 degrees, a "complementary" with the saturation times 0.382 and brightness 81, a "contrast" with the brightness times 0.382.

```
node ~/.claude/skills/palette/palette.mjs '#00B2A9' --reel --accent-brightness 95
```

that is a poster palette, four colors that sit well on one sheet. it is not a ui system: it has no page, no type, no states, and nothing in it checks that two of its colors can be read together. the method also leaves the accent's brightness open, which is what the flag sets. use it to explain the method. use the tokens to build.

## using the result

- show it on a real screen of the user's product, light and dark, before anything goes into a token file. they say yes, or they move one.
- the output says `proposed`. in a brand file it stays proposed until they say so.
- once picked, the colors live where the project keeps them. the script is not run again on every build.
