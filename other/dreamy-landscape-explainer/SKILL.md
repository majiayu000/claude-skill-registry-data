---
name: dreamy-landscape-explainer
description: Make a faceless 9:16 how-to reel where each step plays out in a soft storybook landscape (a flower hill, a green valley under peach clouds, a door at dusk) with faint 0s and 1s in the sky. A two-line headline, bold white over peach serif italic, builds out of blur. Frosted glass cards act out the step. Lines type, a cursor clicks, a dark terminal ticks lines off. It ends on a cream card. You bring a short script and a narration, or no voice at all. Use for "dreamy explainer reel", "clouds and hills background with glass cards", or a faceless tutorial about an app or an AI tool. Not for explainers on light grey (clean-grey-explainer), launch promos (product-launch-promo) or a person on camera with glass objects (glass-ui-graphics).
---

# Dreamy landscape explainer

A faceless, narrated how-to. The dream landscape gives it a mood; the glass cards do the explaining. Every step on screen is something the viewer could do themselves. 1080x1920, 60 fps.

## Needs

- macOS or Linux, ffmpeg, Node, Google Chrome, and the Python environment from this repo's `install.sh`
- The `reels-shared` skill next to this one (sounds and music beds). `install.sh` installs it.
- Blender, only to make new landscapes. Five finished ones are included.

## Steps

`T=~/.claude/skills/dreamy-landscape-explainer/tools/dream`

A project is a name, made in `$REELS_HOME` (default `~/reels`), or a path to a folder.

| Step | Command | What to look at |
|---|---|---|
| 0. See one | `$T new demo --example`, `$T build demo`, `$T sheet demo` | The worked example, silent, 33 seconds. `qa/sheet.jpg` |
| 1. Start | `$T new <project> [voice.mp3]` | Without a voice file you get the starter, a silent reel that shows the parts |
| 2. Cut the voice | write `lines` in `reel.json`, then `$T voice <project>` | Each line must match the narration word for word. It cuts at the quietest point and warns when there is no real pause |
| 3. Write the scenes | `scenes.py` | Read `docs/style.md` first; copy from `examples/cake-orders/scenes.py` |
| 4. Build | `$T build <project>` | Scene table, sounds, safe-area warnings |
| 5. Check | `$T check <project>`, then `$T sheet <project>` | Must say ok, and "every frame is the same". Then look at `qa/sheet.jpg` and `qa/cuts.jpg` yourself |
| 6. Render | `$T render <project>` | A few minutes for a full reel: run it in the background |
| 7. Verify | `$T verify <project>` | Every word heard, -14 LUFS, peak under -1, no black frames, right length. Look at `qa/final_cuts.jpg` |
| 8. Deliver | `$T deliver <project> [folder]` | The final and a phone preview, in `<project>/final` or your folder |

**The narration** is a file you recorded, or any text-to-speech you have the rights to use. If it is a video, take its sound first: `ffmpeg -i clip.mov -vn voice.mp3`. In `reel.json`, `lines` holds `["the line", gap in seconds after it]`, and `names` holds words the listener may misspell ("Counter Studio, Shopify."). Ask before spending the person's money on a voice.

**No narration**: leave `voice` empty and give each line its length instead of a gap (`["text", seconds]`). Add about one second a scene for reading. A voice can be added later.

**New landscape**: copy a file in `assets/worlds/recipes/`, change it, `$T world <name> --draft`, look at the draft it names, then `$T world <name>`. `--regrade` changes only light, colour and softness, in seconds, while Blender's raw picture is still in the temp folder. Everything in a world is generated in code, so there is nothing to license.

## Keep these or it stops being the style

1. A soft-focus landscape in every step, never sharper than the cards on top, with the 0s and 1s in the sky.
2. Every scene opens wide and settles in 0.6 s, then pushes in slowly. The engine does it.
3. The two-line headline in the same place each time: bold Inter, then peach serif italic, lower case, ending in a full stop, two to five words a line.
4. Glass and terminal cards that DO the step. Something is typed, clicked, dragged or finished every half second to second.
5. Colours have jobs. Orange = being pressed. Lime = done, or the good one. Peach = the second line. Nothing else is coloured except app icons and logos.
6. The words blur away, the parts fade, the world is empty for a beat, then a hard cut. At most one circle reveal per reel.
7. A cream end card with nothing on it but an icon, two lines and a small fact.

## Change these every time

The places and props (once these five have been seen, make at least one new world for each reel), the order of worlds, which parts are used, the hook cards, the subject, icons, words, silk colour and music.

## Good habits

- Fifth-grade words. One idea a scene.
- Made-up customers and prices are fine as examples; put "example" on screen in that scene.
- Never put a private URL, a key or a real customer's name on screen.
- Copy real product screens from a real screenshot, with the real labels. Use the product's own logo file from its brand page and never redraw one. Put it in the project as `assets/img/<name>.svg` and point to it from `scenes.py`. The icons in `assets/logos/` are neutral drawings for the made-up app in the example.
- Any person in a picture is fictional, licensed, or has said yes.
- The sound is set by measuring, not by ear. Say so, ask the person to listen once, and take their word over the numbers.

## Making pictures

This style can make its own pictures with an image model, through `~/.claude/skills/reels-shared/tools/picture.py` (Gemini or OpenAI key) or
an image tool already connected to Claude. Read `~/.claude/skills/reels-shared/docs/pictures.md` first: say the count and get a yes before spending.

- **Make:** a new landscape, when Blender is not installed, or an object for a card.
- **Look:** "soft painterly dream landscape, rolling grass hills, big pastel clouds, golden haze, fine grain, empty middle for text".
- **Options:** `--shape 9:16`.

## Files

`docs/style.md` the look, motion, timing and sound plan with numbers. `engine/dream.py` the parts, `engine/dream.js` motion, `engine/dream.css` look. `tools/` the commands. `starter/` what a new project begins with. `examples/cake-orders/` the worked example: an invented app learns to answer a bakery's orders (scenes, script and word times, no voice file). `assets/` worlds and recipes, fonts (Inter, Lora, JetBrains Mono, all open licence) and icons.

Sounds and music come from `reels-shared`. They were made in code and are free to use. For your own track, put its path in `music.file` in `reel.json`.
