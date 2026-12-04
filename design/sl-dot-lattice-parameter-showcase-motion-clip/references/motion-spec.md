# Motion spec: Dot lattice parameter showcase

Every time is in clip seconds at 30 fps with the default timing (`timing` moves them, see SKILL.md). The clip is built from six
beats and a finale; between two beats there is a settled gap (0.30 s by default) and a reviewer's still sits in the middle of it,
so no two beats ever overlap at a still. Curves: `out` is `cubic-bezier(0.33, 1, 0.68, 1)`, `in` is `cubic-bezier(0.32, 0, 0.67, 0)`
(accelerating), `inOut` is `cubic-bezier(0.65, 0, 0.35, 1)`, `run` (the slider's and the lattice's own run) is
`cubic-bezier(0.37, 0, 0.63, 1)`: an ease in and out without the steep middle of `inOut`, so a thumb and the picture behind it
change evenly while they run. Every movement lasts 0.30 s or more and nothing is instant. Nothing is random: the position, size,
stroke and colour of every dot are formulas of the seven numbers (six settings and the closing wave) and of the dot's place, so a
frame is a pure function of the clip time.

## The first picture (0 to 0.20 s)

Frame 0 is whole: the opening line with its accent bar, the panel with six grey sliders at rest, the plain lattice (841 dots, 9 units
across, pitch 23.2). Nothing moves until the first highlight starts at 0.20 s.

## One beat (a = 0.20, 1.20, 2.20, 3.20, 4.20, 5.20 s)

| When | What | Curve |
|---|---|---|
| a to a + 0.30 | the highlight (the pill under the row's words, drawn before every row so the words lie over it) glides one row down; at the first beat it fades in instead. The row's name and number turn from the muted ink to the ink | inOut |
| a + 0.15 to a + 0.65 | the slider's thumb slides from the rest value to the set one, the filled part of the track grows with it and the number counts (an integer, each frame) | run |
| a + 0.15 to a + 0.45 | the thumb and the filled part turn from grey to the accent; a row that has been moved stays accent | inOut |
| a + 0.20 to a + 0.70 | the lattice follows the thumb: the setting's number (`--pa` to `--pf`, 0 to 1) runs from 0 to 1 | run |
| a + 0.70 | the beat is settled; the next one begins at a + 1.00 | |

The cause comes first: the highlight before the thumb, the thumb before the lattice (the lattice starts 0.05 s after the thumb did
and ends 0.05 s after it). The lattice follows the thumb on the same curve, so at every moment the picture shows about as much of
a setting as the slider has been moved: the setting's number is never ahead of the slider's progress and never more than 0.2
behind it, and it never moves by more than 0.12 in one frame (the tests check both). Nothing waits for the thumb to arrive and then
jumps. Every dot takes its own part of the setting's run (a quarter of it is spread by the dot's place), so the answer is a ripple
and every dot is under way during most of the slider's travel.

| # | Setting | What it does to a dot | Ripple |
|---|---|---|---|
| 1 | `--pa` size | the diameter goes from 9 units to a value between 4.5 and 21.5 by the dot's place on the diagonal: a halftone, large at the top left, small at the bottom right | from the top left |
| 2 | `--pb` gap | the pitch goes from 23.2 to 30 units (the lattice from 650 to 840 units across, about 30 %) | none, all dots together |
| 3 | `--pc` stagger | every row is lifted by a sine along the row (18 units, 1.1 periods per half-width, the phase drifting 0.35 rad from row to row); every row slides sideways by a slow sine over the rows (a quarter of the pitch at most, so rows a few steps apart slide against each other); and every other row slides a quarter of the pitch, opposite ways | from left to right |
| 4 | `--pd` density | a dot is kept while its distance from the middle (0 to 1.41, in half-widths) is below a radius that closes from 1.56 to 0.86 (`0.86 + 0.70 (1 - setting)^2`: fast at first, slowly at the end, so the share of dots left follows the number on the panel and about three quarters are left half way); over the last 0.14 of it the dot shrinks away, so the square becomes a disc with a soft rim | none, by distance |
| 5 | `--pe` tilt | the dot becomes a stroke 2.1 times as long and 0.66 times as thick, turned along a vortex round a centre at (-0.16, -0.12): a quarter-turn and a 26-degree spiral twist from the direction to the centre; dots near the centre stay round | from the centre of the vortex |
| 6 | `--pf` tint | the colour goes from the ink to one of three tones of the accent family by the dot's distance from the vortex's centre (shaken a little by a low-discrepancy sequence): the tone that stands out most from the ground at the centre, the accent in the middle, the other tone at the rim. The share of ink is (1 - f)(1 - f / 2) for a dot's own progress f, a little quicker than a straight mix, so that the first third of the slider already shows colour | along the anti-diagonal |

The numbers on the panel are what the sliders say: by default Size 18 to 76, Gap 30 to 64, Stagger 0 to 100, Density 100 to 58,
Tilt 0 to 62, Tint 0 to 88. A clip can show its own (`copy.knobs[i]` as `{ name, from, to }`, whole numbers 0 to 100): they set where
the thumb and the filled part of the track start and end and what the number counts from and to, on the same run as the thumb; the
lattice's own run (0 to 1, 0.05 s behind the thumb) is the same whatever the numbers are.

## The finale (6.20 to 8.25 s)

| When | What | Curve |
|---|---|---|
| 6.20 to 6.65 | the panel (with its highlight) fades while it slides away (60 units left in 16:9, 70 down in 9:16); the opening line fades while it rises 28 units | in |
| 6.35 to 7.15 | the lattice (wrapper `#lm`) glides to its finished place (centre 960, 466 in 16:9; 540, 752 in 9:16: in the middle sideways, above the middle of the height) and grows by 6 % (19 % in 9:16, 26 % with a `brand`, whose lattice starts smaller) | inOut |
| 7.05 to 7.95 | one wave (`--pw`, 0 to 1) runs from the centre to the rim: the dots on its front grow by 60 % and are pushed 8 units outwards; they come back as it passes | linear |
| 7.30 to 7.85 | the closing line comes up from 34 units below its place and fades in (a `brand` is not part of this: it is on the picture from the first frame, has no track and never moves; without `brand` nothing of it exists in the picture) | out |
| 7.80 to 8.25 | the accent bar under the closing line's first half is drawn on, from the left | out |

Nothing moves after 8.25 s: 1.35 s of stillness, at least 1.2 s by the rules. The clip is 9.6 s, 288 frames.

## Sections and held moments

Eight sections (the engine allows at most eight), one reviewer still each, at the section's start plus its hold offset
(`max(0.68 d, d - max(0.4, 0.15 d))`); the effect solves each section's length so that the still lands in the middle of the
settled gap:

| Section | Still at | Shows |
|---|---|---|
| ready | 0.14 s | the first picture |
| knob1 | 1.05 s | slider 1 moved: the halftone |
| knob2 | 2.05 s | slider 2 moved: the lattice has opened up |
| knob3 | 3.05 s | slider 3 moved: the rows are waves that slide against each other |
| knob4 | 4.05 s | slider 4 moved: the disc |
| knob5 | 5.05 s | slider 5 moved: the swirl |
| knob6 | 6.05 s | slider 6 moved: the accent tones |
| closing | 9.12 s | the closing line under the finished lattice (in the middle sideways, above the middle of the height), no panel |

The marketplace poster is the frame at 8.925 s (frame 268; `meta.preview.poster` in `effect/index.mjs`), in the middle of the
final stillness (8.25 to 9.6 s).

## What to keep when you change the effect

- Frame 0 is a whole picture; nothing enters from nothing.
- The cause comes first: the highlight and the thumb before the lattice; the lattice never moves before its slider does and never
  runs ahead of it. It follows the slider on the same curve, a few frames behind: no setting waits for the thumb to stop and then
  changes in a few frames.
- No movement shorter than about 0.3 s, none in the last 1.2 s, and every still on a frame where nothing moves (the compile
  fails otherwise); leave a settled gap between beats.
- Draw the highlight under the words, leave no glow or outline behind when a movement ends, and draw nothing from a random
  number: derive every dot from formulas of its place, so two renders are identical.
- Keep the lattice inside the picture (16:9: within y 90 to 990 and x 900 to 1824; 9:16: below the title's bar and above the
  panel) and keep two dots from touching once the gap and stagger settings are on.
