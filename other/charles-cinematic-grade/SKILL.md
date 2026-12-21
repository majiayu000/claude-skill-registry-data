---
name: charles-cinematic-grade
description: "Gives any photo a cinematic film grade in five moves, in order: a prism that splits the light into a rainbow edge, film grain, halation and bloom on the bright parts, exposure, then darker, slightly blue shadows. Says each move's settings and hands back every step and a before and after. Use when someone wants a photo to look cinematic, filmic or like a movie still."
compatibility: "Python 3 with numpy, Pillow and SciPy (uv runs them with nothing to install). Reads JPEG, PNG, TIFF and WebP; HEIC with pillow-heif. Any OS."
---

# Goal

A photo that looks like a still from a film: the light splitting into a rainbow at one edge, fine grain, a warm glow
round the bright parts, a little more light, and deep, slightly blue shadows, with skin left as it was. Every move
is visible at the size the photo will be seen, and none of them looks like something laid on top of the photo.

# The five moves

Always these five, in this order, each one added to the result of the one before. The order follows the light: the
prism sits in front of the lens, so its rainbow gets grain and glow like everything else in the frame, and exposure and
shadows come last, the way a print is made from the negative, so they act on the grain and the glow too.

| Move | What it imitates | What the script does |
| --- | --- | --- |
| 1 Prism | A glass prism held against one edge of the lens | Colour fringes that grow toward the frame's edges (none in the middle third), a soft mirrored ghost inside the glass, and a soft spectrum where the glass ends that widens and bows slightly, brightest where the photo has light to split |
| 2 Grain | The specks of silver and dye that make up a film image | Fine specks and their clumps, mostly mono with a little colour, strongest in the mid-tones, drawn at the size the photo will be seen |
| 3 Halation and bloom | Light bouncing back through the film round bright things; the soft glow of a diffusing lens | A red-orange rim outside the brightest parts, and a faint warm glow round them that leaves their detail |
| 4 Exposure | More light reaching the film | A gain in linear light, with a shoulder that rolls the highlights into white instead of clipping them |
| 5 Shadows | The cool, deep shadows of graded film | Everything below mid-grey darker, most in the deep shadows, and a little bluer where you can see into them; pure black and skin stay as they were |

# Steps

`<skill>` is this skill's folder.

## 1. Read the photo

Look at it, then write one line each: where the brightest light is (window, lamp, sun, sky, or none), where any faces
are, and where the photo will be seen. Turn that last line into `--view`, the photo's width in pixels as people see it:

- a phone, in a post or a story: 1080 (the default; use it and say so when the person doesn't say)
- a desktop wallpaper or a slide: 1920; a page or a README: the width it's shown at, like 600
- a print: its width in inches times 150

Why: grain drawn at a 4,000 px photo's own size averages away when the photo is shown 1,080 wide, and grain drawn for a
phone looks like sand on a big print. The script sizes the grain and the fringes for `--view`.

## 2. Place the prism

```
Is there a bright light in the frame (a window, a lamp, the sun, a bright sky)?
├── Yes, near an edge → that edge (--side auto finds it; the printout says how much light each edge has)
│   └── Would the spectrum cross a face, eyes or a logo? → --span the stretch of that edge that has light and no face
├── Yes, but in the middle → --side the nearer edge and --reach 0.3 to 0.35, so the spectrum passes close to the light
└── No (overcast, evenly lit, night with no lights) → --spectrum 0.35, and tell the person the rainbow has little
    light to split: a photo with a light in it shows this move best
```

- Never let the spectrum cross a face or eyes: there it reads as a smudge on the person, not as light.
- `--span` runs top to bottom for a left or right prism, and left to right for a top or bottom one, as two fractions
  (`0.05,0.45` is the top 5% to 45% of a side edge).
- The spectrum is strongest over bright parts and fades over dark ones, because a prism can only split light that's
  there. Don't raise `--spectrum` past 0.9 to force a rainbow over a dark area: it turns into a stripe of paint.

## 3. Run it

```bash
uv run --with numpy --with pillow --with scipy python <skill>/scripts/grade.py photo.jpg out/ --view 1080
```

Add the prism's settings from step 2. Without uv: `pip install numpy pillow scipy`, then `python3
<skill>/scripts/grade.py ...`. HEIC needs `--with pillow-heif` too; a RAW file (DNG, CR3, NEF, ARW) needs exporting to
JPEG first. A photo with a long side over 4,096 px is shrunk to 4,096 first: pass `--long-side 0` for a print that needs
every pixel. It takes about 6 seconds for 12 megapixels.

It writes `0-before.jpg` to `5-shadows.jpg` (each state is the one before plus one move), `<photo>-cinematic.jpg`,
`before-after.jpg`, `steps.jpg` and `settings.json`, and prints one line per move with its settings.

When the person asks for fewer moves, switch the rest off: `--spectrum 0 --ghost 0 --fringe 0` (prism), `--grain 0`,
`--halation 0 --bloom 0`, `--exposure 0`, `--shadows 0 --cool 0`.

## 4. Check every move at the viewing size

Open `0-before.jpg` to `5-shadows.jpg` at the `--view` width (or `steps.jpg`, then the states for the small moves). For
each move, name in a few words what changed where. Then fix what fails, with the numbers below:

| Move | Fails when | Fix |
| --- | --- | --- |
| Prism | The spectrum crosses a face, or is brighter than the light it comes from | Move it with `--span` or `--reach`; `--spectrum 0.4` |
| Prism | You can't find the spectrum | `--spectrum 0.9 --band 0.16`, or place it where the light is (step 2) |
| Grain | It looks like coloured noise or sand, mostly in the shadows | `--grain 0.6` |
| Grain | You can't see it at the viewing size | Check `--view` first; then `--grain 1.4` |
| Halation | The printout says nothing is bright enough to glow | `--threshold 0.75`, never under 0.7: below that the halo starts circling bright skin. Still nothing: say the glow stays small |
| Halation | Over 20% of the frame is above the threshold (a big sky) and every edge against it turns red | `--halation 0.4` |
| Exposure | A bright wall, sky or face turns flat white | `--exposure 0.15` (auto already stops before 2% of the frame turns white) |
| Exposure | You can't see it, and the printout says it was held back | Leave it: more light would blow out the brightest parts. Say so |
| Shadows | The shadows look navy | `--cool 5` |
| Shadows | The shadows lose their detail | `--shadows 8` |

Rerun after each fix: a run takes seconds. A move that still fails after two fixes stays at its gentler setting, and
you say why in the delivery. Never drop a move on your own: if it has little to work with (no light for the prism and
the halo, a photo that's already bright), keep it small and say so.

## 5. A set of photos

Grade every photo in a set with the same grain, halation, bloom, exposure, shadows and cool settings, and place the
prism per photo. A set graded at different strengths doesn't read as one film.

# Deliver

Hand back `<photo>-cinematic.jpg`, `before-after.jpg` and `steps.jpg` from the output folder, and five lines, one per
move, from the printout: what it did, in plain words, and its settings (side, span and strength for the prism; grain
strength and the width it's sized for; the glow's threshold, how much of the frame it starts from, halo and bloom;
exposure in stops; how much darker and bluer the shadows got). Then anything that stayed small, and why.
