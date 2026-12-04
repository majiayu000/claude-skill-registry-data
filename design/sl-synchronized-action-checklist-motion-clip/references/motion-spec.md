# Motion specification

Everything the clip does, in seconds and frames at 30 fps (frame 0 is the first frame; time = frame / 30). Read this
before you change a relationship the clip depends on. Content (copy, cover photo, palette, aspect, timing) changes in
`clip.json`; motion lives in `effect/index.mjs`.

## What the clip is

One shot, from the first frame to the last. A heading with three checklist rows, and a phone showing a post editor. For
each step the phone does something first and, 0.25 s later, the matching row ticks: the cover photo is picked, the
clip is trimmed, the schedule switch goes on. Then one closing beat on the phone: the Draft tag becomes Scheduled and the
Post button turns into the scheduled state. Nothing enters, leaves or cuts away; there is no title card, no summary
card and no end card. After the closing beat the picture holds still to the last frame (1.78 s).

## Timeline (default timing, 7.5 s, 225 frames)

| time (s) | frames | what happens |
|---|---|---|
| 0 to 1.15 | 0 to 34 | frame 0 is the whole picture: heading, three empty boxes, the phone with its status bar, the Draft tag, the chip Choose cover, the clip at 0:42 with its handles at the ends, the switch off, the Post button. Nothing moves |
| 1.15 to 1.45 | 35 to 43 | step 1, the phone: the selection ring fades in and closes on the photo (0.3 s, eased); the chip swaps to Cover set at 1.25 s and pops until 1.50 s |
| 1.40 to 1.65 | 42 to 49 | row 1 ticks |
| 2.85 to 3.25 | 86 to 97 | step 2, the phone: both handles slide in, the cut-off ends dim, the bars between the handles shorten; the length changes to 0:28 at 3.20 s |
| 3.10 to 3.35 | 93 to 100 | row 2 ticks |
| 4.55 to 4.85 | 137 to 145 | step 3, the phone: the knob slides across and the switch fills with the accent (0.3 s, eased) |
| 4.80 to 5.05 | 144 to 151 | row 3 ticks |
| 5.30 to 5.60 | 159 to 168 | closing beat, the tag: Draft becomes Scheduled in the accent colour (a cut at 5.30 s) and the new tag pops from 0.8 to full size |
| 5.42 to 5.72 | 163 to 171 | closing beat, the button: it swells by 5 % to its peak at 5.54 s, where it becomes the scheduled state (accent colour, Scheduled · Sat 7:30 AM; a cut, hidden by the swell), and settles |
| 5.72 to 7.5 | 172 to 224 | the whole picture holds still (1.78 s) |

The actions start at `timing.first` and then every `timing.gap` (1.15, 2.85, 4.55 s). Each tick starts `timing.lead`
(0.25 s) after its action (1.40, 3.10, 4.80 s). Between an action and its tick the phone is already moving, so the
eye follows the phone first and the list confirms it. The cover pick and the switch take 0.3 s, so each is just
finishing as its row ticks; the trim takes 0.4 s. The closing beat starts 0.5 s after the last tick (0.25 s after it has
finished), the button follows the tag by 0.12 s.

The marketplace poster is the frame at 6.6 s (`meta.preview.poster` in `effect/index.mjs`), in the middle of the final
stillness: the finished picture, three ticks done, the tag and the button Scheduled. The platform's own choice when a
preview names no moment, the 60 % frame (4.5 s), would show two ticks done, the third row empty, the switch still off and
the third action 0.05 s from starting: "two done, the third about to happen".

## Sections and held moments

Five sections cover the clip; each has one held moment (the picture a still is cut from): `start + max(0.68 x length,
length - max(0.4 s, 0.15 x length))`.

| section | span | held at | frames | shows |
|---|---|---|---|---|
| ready | 0 to 1.15 s | 0.78 s | 23 and 24 | nothing done: three empty boxes, Choose cover, 0:42, switch off |
| cover | 1.15 to 2.85 s | 2.45 s | 73 and 74 | cover set (ring, Cover set), row 1 ticked |
| trim | 2.85 to 4.55 s | 4.15 s | 124 and 125 | clip trimmed to 0:28, rows 1 and 2 ticked |
| switch | 4.55 to 5.469 s | 5.17 s | 155 and 156 | switch on, all three rows ticked, the tag still Draft, the button still Post |
| scheduled | 5.469 to 7.5 s | 7.10 s | 213 | the tag Scheduled, the button Scheduled · Sat 7:30 AM |

Every movement has ended before the held moment of its section; the two frames a still can land on are identical. The
switch section ends where it does so that its held moment lies halfway between the end of the third tick (5.05 s) and
the start of the closing beat (5.30 s); the engine computes that split from the timing, and refuses a combination that
cannot be made to fit. The six evenly spaced research frames (0.625, 1.875, 3.125, 4.375, 5.625, 6.875 s) all show the
complete picture; none is blank (the 5.625 s frame is the button settling, already in its scheduled state).

## Step 1: the cover is picked (action at `first`, 1.15 s)

| part | change | time | curve |
|---|---|---|---|
| selection ring | opacity 0 to 1 | 1.15 to 1.45 s | smooth |
| selection ring | scale 1.06 to 1 (it closes in on the photo) | 1.15 to 1.45 s | smooth |
| chip Choose cover | hidden (a cut) | 1.25 s, frame 38 | none |
| chip Cover set | shown (a cut) at the same frame, scale 0.8 to 1 | 1.25 to 1.50 s | backOut (a small overshoot) |

The chip swap is a cut, not a cross-fade: a cross-fade shows two labels on top of each other for three frames.

## Step 2: the clip is trimmed (action at `first + gap`, 2.85 s)

| part | change | time | curve |
|---|---|---|---|
| both handles | slide in by the cut: 69 units each in 16:9 (92 in 9:16) | 2.85 to 3.25 s (`timing.trim`) | inOut |
| the two cut-off ends | a veil grows from the outer edge to the handle, moving with it | 2.85 to 3.25 s | inOut |
| the top and bottom bars | shorten from both ends to the handles | 2.85 to 3.25 s | inOut |
| the length 0:42 | hidden (a cut) | 3.20 s, frame 96 | none |
| the length 0:28 | shown (a cut) at the same frame | 3.20 s | none |

The cut-off share follows the two lengths: `clipAfter / clipBefore` of the strip is kept, the rest is split evenly over
the two ends (a sixth each for 0:42 to 0:28, limited to 5 % to 40 %). Lengths that are not written as m:ss use a
sixth. The six frames of the strip are the cover photo cropped and zoomed differently, so the strip reads as a run of
video frames.

## Step 3: the schedule goes on (action at `first + 2 x gap`, 4.55 s)

| part | change | time | curve |
|---|---|---|---|
| knob | moves 33 units right (16:9; 44 in 9:16) | 4.55 to 4.85 s (`timing.toggle`) | smooth |
| switch | colour from the palette's switch-off grey to the accent | 4.55 to 4.85 s | smooth |

## Step 4: the closing beat (starts 0.5 s after the last tick, 5.30 s)

| part | change | time | curve |
|---|---|---|---|
| tag Draft | hidden (a cut) | 5.30 s, frame 159 | none |
| tag Scheduled | shown (a cut) at the same frame, scale 0.8 to 1; accent background, the tick colour for its text | 5.30 to 5.60 s | backOut |
| button | scale 1 to 1.05 (the swell) | 5.42 to 5.54 s | out |
| button | scale 1.05 to 1 (it settles) | 5.54 to 5.72 s | inOut |
| button, its words and its colour | the Post label and the dark fill are replaced (cuts) by the scheduled label (`copy.screen.buttonDone`) on the accent colour | 5.54 s, frame 166 | none |

The tag and the button swap with a cut under a motion, like the chip in step 1: a cross-fade would show two words on top
of each other. The 5 % swell is 20 units across the 411-unit button in 16:9 (10 on each side): it stays inside the
screen's 24-unit margin.

## The ticks (row i, starting at t = action + `timing.lead`)

| part | change | time | curve |
|---|---|---|---|
| accent square inside the box | opacity 0 to 1 | t to t + 0.10 s | linear |
| accent square | scale 0.55 to 1 | t to t + 0.20 s | expoOut |
| tick mark | drawn left to right (clip from 100 % to 0 % hidden on the right) | t + 0.05 to t + 0.25 s | out |
| the box | scale 1 to 1.1, then back to 1 | t to t + 0.10 s (out), then to t + 0.25 s (inOut) | |

The tick mark is an inline SVG path (the bundled Barlow has no tick glyph). It is drawn in the palette's tick colour,
which is dark in all three palettes.

## Curves

| name | CSS |
|---|---|
| linear | `linear` |
| out | `cubic-bezier(0.33, 1, 0.68, 1)` |
| inOut | `cubic-bezier(0.65, 0, 0.35, 1)` |
| expoOut | `cubic-bezier(0.16, 1, 0.3, 1)` |
| backOut | `cubic-bezier(0.34, 1.56, 0.64, 1)` |
| smooth | `cubic-bezier(0.37, 0, 0.63, 1)` (sine in-out: a 0.3 s move is spread over all its nine frames) |

A cut is keyed half a frame before the frame it lands on, so it shows from that frame on whatever the rounding.

## Relationships to keep

- The phone acts first and its row ticks `lead` later, for all three steps.
- Frame 0 is complete. Nothing enters or leaves, and no layer is animated as a whole: the only moving parts are the
  ones listed above.
- The closing beat follows the last tick, and the picture holds for at least 1.2 s after it (`first + 2 x gap + lead`
  must be 5.3 s or less at 7.5 s; the run refuses a timing that leaves less).
- The phone's actions are never a hard cut: 0.3 s (the trim 0.4 s), eased both ends. Text swaps are cuts, but under a
  movement (the chip's pop, the tag's pop, the button's swell).
- Each held moment is a settled picture: no track changes between the two frames its still can land on.
- Text swaps are cuts, not cross-fades.
- The status bar (time, signal, Wi-Fi, battery) never changes.
- Heading and rows never share a box with the phone: in 16:9 the list ends at x 1035 and the phone starts at x 1198.5;
  in 9:16 the list ends 60 units above the phone. Each piece of text has its own area, so the layout check of the
  render (text hidden under another element) has nothing to flag.

## Timing options

`clip.json` takes `timing.first`, `timing.gap`, `timing.lead`, `timing.trim`, `timing.toggle` and `timing.coverFocus`
(ranges in SKILL.md). Everything above moves with them: the held moments are placed from the sections, which follow
the actions, so the stills always land on settled pictures. A value out of range, or a last tick too close to the end,
stops the run with the name of the field.

## Checks that go with this

- The preview and the film are compared at every held moment with a masked SSIM of 0.98 or more (the default example
  measures about 0.99 in 16:9 and 9:16).
- `qa/holds.jpg` in a project folder shows the five held moments of the film; look at it before you deliver.
- The film is 7.50 s, 225 frames, 30 fps, no frame blank, and `scripts/validate-video.mjs` passes.
