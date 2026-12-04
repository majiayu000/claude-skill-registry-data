# Motion spec: Cross-device sync reveal

Every time is in clip seconds at 30 fps with the default timing (`timing` moves them, see SKILL.md). One beat hands over to the
next without a stop: the moments where a reviewer's still sits (1.00, 1.70, 2.40 and 3.60 s) are on whole frames, the earlier
beat ends on that frame and the later one begins on it, and wherever no still is needed the next beat starts 0.1 to 0.15 s
before the last move of the one before it ends. Curves: `out` is
`cubic-bezier(0.33, 1, 0.68, 1)`, `inOut` is `cubic-bezier(0.65, 0, 0.35, 1)`, `expoOut` is `cubic-bezier(0.16, 1, 0.3, 1)`,
`backOut` is `cubic-bezier(0.34, 1.56, 0.64, 1)`. A cut is a hard switch keyed half a frame early, so it lands on a frame.
Every movement lasts about 0.3 s or more; the only instant things are cuts of text, and each one sits under a 0.3 s pop.

## The close-up (0 to 2.70 s): the phone does the task

One step is a tap, then its result. For step n (taps at a = 0.30, 1.00, 1.70):

| When | What | Curve |
|---|---|---|
| a to a + 0.3 | a ripple ring closes on the box (scale 0.7 to 1.9, opacity up and down) and the row presses (scale 0.985 and back) | out |
| a + 0.12 to a + 0.42 | the box pops (scale 1.1), the accent fills it (scale 0.55 to 1) and the tick is drawn (clip) | out, expoOut |
| a + 0.3 to the next beat (0.4 s) | the label is struck from left to right with a 1.5-unit line and dims to the muted ink; the bar grows by a third; all three at a steady pace, so the step is still moving where the next beat begins | linear |
| a + 0.35 | the counter text changes (cut: 0 of 3 done, 1 of 3 done, ...) | cut |

Each step ends where the next beat begins (1.00 s, 1.70 s, 2.40 s). The share button wakes from 1.90 to 2.40 s (field colour to
accent) and is pressed at 2.40 s: scale 1 to 0.88 over 0.1 s and back at 2.70 s, with a ripple from 2.40 to 2.85 s.

## The pull-back (2.55 to 3.60 s)

`#cam` (the world) and `#bg-grid` (the grid, which lies behind the line) get the same three tracks, `inOut`: scale from the
start size to 1 (2.45 in 16:9, 2.7 in 9:16), x and y from the offsets that keep the focus point at the middle of the first
frame to 0. At 3.60 s the world is the canvas: 16:9 is 1920 x 1080 units and 9:16 is 1080 x 1920. Nothing else is animated
by the camera; the line is fixed to the canvas.

## The pulse and the answers (3.60 to 5.7 s)

| When | What |
|---|---|
| 3.60 | ring 1 leaves the phone's centre: its radius runs linearly from 60 px to 1750 px (1900 in 9:16) over 1.6 s, opacity 0 to 0.9 over 0.12 s and back to 0 (curve `in`). Ring 2 follows 0.22 s later, 1.5 s, thinner, peak 0.6. Both are drift tracks (they may be moving at a held moment) and lie in the backdrop layer, so they pass behind every screen and behind the line and are seen only between the screens. The phone's edge light comes up. |
| 3.90 laptop, 4.20 watch, 4.50 log, 4.80 thread | the edge light rises (0.3 s); a narrow band of light (16 % of the face) sweeps across the face (0.5 s, inOut), drawn first on the face so its words and shapes lie over it; when the band has passed the edge light fades to nothing (0.4 s, inOut), so no glow is left on a finished screen. The phone's edge light does the same from 3.60 s. |
| answer + 0.18 | the state changes. Laptop: the three rows tick 0.1 s apart, the bar fills (0.5 s), at +0.48 the counter and the badge change (cut) and the badge pops (backOut, 0.3 s). Watch: the ring fills (0.7 s, inOut), at +0.58 the number changes (cut) and pops. Log: the three dots light and their words change 0.1 s apart (dot colour 0.3 s, word cut at +0.15 and pop 0.3 s). Thread: the reply rises 24 units (0.4 s, out), scaling 0.92 to 1, opacity 0.2 s. |

The order is fixed: the laptop (nearest the phone), the watch, the log, the thread. The edge light always comes before the
change it announces.

## The line and the stamp (4.90 to 6.15 s)

| When | What | Curve |
|---|---|---|
| 4.90, 5.20 | the first half and then the second half come up from under their own lower edge (clip from the top, 30 units of rise) over 0.4 s | out |
| 5.50 to 5.90 | the marker sweeps left to right behind the second half; the words turn to the ink-on-accent colour | inOut |
| 5.80 to 6.15 | the stamp pops from 0.3 to 1 (opacity over 0.1 s) and its tick is drawn 5.85 to 6.15 (it begins 0.1 s before the marker is done) | backOut, out |
| 5.80 to 6.15 | only with `brand`: the brand line fades in and rises 16 units, together with the stamp; without `brand` nothing of it exists in the picture | out |

Nothing moves after 6.15 s: 1.75 s of stillness, at least 1.2 s by the rules.

## Sections and held moments

Six sections, one reviewer still each, at the section's start plus its hold offset (`max(0.68 d, d - max(0.4, 0.15 d))`); the
effect solves each section's length so that the still lands on the frame where what it shows hands over to the next beat:

| Section | Still at | Shows |
|---|---|---|
| ready | 0.20 s | the phone, nothing done |
| step1 | 1.00 s | step 1 done (the frame the second tap lands on) |
| step2 | 1.70 s | steps 1 and 2 done |
| steps | 2.40 s | all three done, the share button ready (the frame the press begins on) |
| pulled | 3.60 s | pulled back, four screens waiting (the frame the camera lands and the ring leaves on) |
| synced | 7.31 s | every screen answered, the line and the stamp |

The marketplace poster is the frame at 7.0 s (`meta.preview.poster` in `effect/index.mjs`), in the middle of the final
stillness: every screen answered, the line and the stamp. The platform's own choice when a preview names no moment, the
60 % frame (4.74 s), would show the laptop and the watch answered and the log answering.

## What to keep when you change the effect

- Frame 0 is a whole picture; nothing enters from nothing.
- The cause comes first: the tap before the tick, the press before the camera, the ring and the edge light before the change.
- No movement shorter than about 0.3 s, none in the last 1.2 s, and every still on a frame where nothing moves (the compile fails otherwise); keep the four hand-over moments on whole frames (multiples of 0.1 s).
- No other screen in the camera's first frame (the offsets and the size are in `LAYOUT.cam`).
