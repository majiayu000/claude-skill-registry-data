---
name: sl-synchronized-action-checklist-motion-clip
description: Make a 7.5-second motion clip in which a three-step checklist and a phone screen move together. For each step the phone acts first (picks the cover, trims the clip, switches the schedule on) and the matching row ticks 0.25 s later; then the phone's Draft tag and Post button turn into Scheduled and everything holds still. One continuous shot with your own words and cover photo, in 16:9 or 9:16 and three palettes. Renders on your machine with HyperFrames.
---

# Synchronized action checklist

A heading, a short checklist and a phone, all on screen from the first frame. The phone shows a post editor drawn for this
skill: a cover photo, a caption field, a clip trimmer and a schedule switch. For each step of the list the phone does
the thing first (it picks the cover, trims the clip, switches the schedule on) and 0.25 s later the matching row ticks,
so the list and the screen prove each other. After the third tick comes one closing beat: the Draft tag becomes
Scheduled and the Post button turns into the scheduled state. Then the picture holds still. It is one shot: no title
card, no summary card, no end card. It renders on your machine with HyperFrames; nothing is uploaded.

## Use this skill when

- You want a short "before you publish" or "how it works" clip where each of three steps has a visible result on a
  screen, and the viewer should see the step and its confirmation together.
- You have your own words for the three steps and, if you like, your own cover photo.
- You need the same clip in 16:9 and in 9:16, or in a palette that matches your series.

## Do not use

- For more or fewer than three steps, long lists, paragraphs, captions or subtitles, voice-over or music. The clip has
  no audio track.
- For a recording of a real app screen. The phone is drawn: it shows only the words in `clip.json`, and the three
  actions (pick a cover, trim a clip, switch a schedule on) are built in. Other actions mean editing `effect/index.mjs`.
- For another product's screen, a logo or any picture of a brand, or a real person's picture: the clip has no logo and no
  brand field. Your own product's name can be written into the copy fields (the heading, a step, the phone's words) and is
  yours to use; the name of another company, product or model may appear in the words only if you have the right to use
  it. Use a cover photo you may use. The bundled default clip names no real company, product or model, and its cover photo
  was generated for this skill and shows no person, text or brand.
- For 4:3 or 3:4: this clip lays out 16:9 and 9:16 only.

## Inputs (`clip.json`)

Copy `examples/default/clip.json` (16:9) or `examples/vertical/clip.json` (9:16) into a new project folder and edit it.
Every field has a default, so leaving one out is allowed, and the example lists them all. But the defaults tell one story
(a post captioned "Sunrise loop before the town wakes", scheduled for Saturday 7:30 AM), and the phone has to tell the same
story as your list: read "Keep the list and the phone in step" below before you edit.

| field | default | meaning |
|---|---|---|
| `aspect` | `16:9` | `16:9` (1920 x 1080) or `9:16` (1080 x 1920) |
| `palette` | `paper` | `paper` (light), `clay` (terracotta), `night` (near black) |
| `copy.title` | Before you post | the heading; one line of about 16 characters at full size. A longer title is first set smaller on its one line (16:9: down to about 105; 9:16: down to about 73); only a title that would have to be smaller than that folds onto two lines, split where they come out most even. A line break written into the title is kept |
| `copy.steps` | three rows | exactly three strings, up to about 26 characters each at full size (36 at the smallest) |
| `copy.screen.time` | 7:12 | the clock in the phone's status bar |
| `copy.screen.app` | New post | the title in the phone's title bar |
| `copy.screen.badge` | Draft | the tag at the right of the title bar |
| `copy.screen.badgeDone` | Scheduled | the same tag after the closing beat, in the accent colour |
| `copy.screen.chip` | Choose cover | the label on the photo before step 1 |
| `copy.screen.chipDone` | Cover set | the label on the photo after step 1 |
| `copy.screen.captionLabel` | Caption | the label above the text field |
| `copy.screen.caption` | one line | the text in the field, one line, up to about 33 characters at full size (38 at the smallest) |
| `copy.screen.clipLabel` | Clip | the label above the trimmer |
| `copy.screen.clipBefore` | 0:42 | the clip length before step 2, written m:ss |
| `copy.screen.clipAfter` | 0:28 | the length after step 2, m:ss; the trimmer cuts the matching share off each end |
| `copy.screen.scheduleLabel` | Schedule | the schedule row's title |
| `copy.screen.scheduleValue` | Sat 7:30 AM | the line under it |
| `copy.screen.button` | Post | the button at the bottom |
| `copy.screen.buttonDone` | Scheduled · Sat 7:30 AM | the button once scheduled, in the accent colour; write the same day and time as `scheduleValue` |
| `assets.cover` | the bundled photo | your own cover photo, see below |
| `timing.*` | see below | when things happen |

Plain letters, digits and common punctuation work in every field (the bundled Barlow has Latin letters only; the
heading, set in Smiley Sans, also takes Chinese). A line that cannot fit even at its smallest size stops
`run.mjs --production` and names the field; shorten it and render again.

## Keep the list and the phone in step

The list and the phone are one picture, so the phone has to say what the list says. When you change the heading or a step,
change the phone's matching fields in the same edit. A clip whose list reads "Schedule for Friday" while the phone says
"Sat 7:30 AM" renders without an error and is still wrong. The phone's three actions are fixed (it picks a cover, trims the
clip, switches the schedule on), so each step of the list belongs to one of them:

| list | what the phone does | fields to rewrite with it (all under `copy.screen`) |
|---|---|---|
| heading | the whole post | `caption` (what the post is about) and the photo `assets.cover` |
| step 1 | picks the cover | `chip` (the label before), `chipDone` (the label after) |
| step 2 | trims the clip | `clipBefore`, `clipAfter` (m:ss, the second shorter than the first), and `clipLabel` if the word changes |
| step 3 | switches the schedule on, then the closing beat | `scheduleValue` and `buttonDone` (the same day and time as each other and as step 3), and `scheduleLabel`, `button`, `badge`, `badgeDone` if the words change |

`time`, `app` and `captionLabel` are the app's furniture: leave them unless they clash with your subject. When you are
done, read the film's held moments as a viewer would: every word on the list and on the phone has to agree.

The run checks the obvious case. When the heading or a step is no longer the default and every text on the phone still is,
`run.mjs` adds one line to `warnings` (printed after a `!`, and listed in `qa/report.json`) that names `chip`, `chipDone`,
`clipBefore`, `clipAfter`, `scheduleValue`, `buttonDone` and `caption`. It is advice, not a failure: `--production` does not
stop for it, so it is easy to miss. Read it as "the phone still shows the demo post" and fix the fields it names.

## Your own cover photo

Put the picture in the project folder next to `clip.json` and name it:

```json
{ "aspect": "16:9", "assets": { "cover": "my-photo.jpg" } }
```

- JPEG, PNG or WebP, any shape. It fills the cover box (411 x 288 in the phone) and the six frames of the trimmer, each
  frame a different, zoomed-in crop of it (2.2 to 2.6 times, from the top left to the bottom right). A landscape photo at 1200 px wide or more looks best; there is nothing to resize.
- `timing.coverFocus` moves the crop of the cover box: `"50% 40%"` keeps the part 50 % across and 40 % down. The default
  is `"50% 50%"`.
- Use a picture you made or may use. Faces and text in the photo are shown as they are.
- The bundled photo is `assets/images/cover.jpg` (a road bicycle at dawn); leave `assets.cover` out to keep it. If the
  user's subject has nothing to do with it and they gave no picture, render the clip anyway, but say in the hand-off note
  that the cover is a placeholder and ask the user for a photo of their own.

## Aspects and palettes

- 16:9: the list on the left, the phone on the right. 9:16: the heading and the list on top, a phone 4/3 as large below.
  `--aspect` on the command line overrides `clip.json`; `examples/vertical/clip.json` is a 9:16 example.
- 9:16 keeps everything that must be read between 200 px from the top and 340 px from the bottom, the part of a Reels or
  TikTok picture that the platform's own interface leaves free: the heading's top edge is at 204 px and the Post button ends
  at 1570 px. The phone's shell runs on to 1652 px, but only its home bar lies below the button. To fit, the 9:16 phone has the
  16:9 phone's width, rows and text (at 4/3) with a shallower cover photo (411 x 141 units instead of 411 x 288) and tighter gaps.
- `paper` has a light phone screen, `clay` and `night` a dark one, so the accent colour reads on every palette.
  The ground, grid and ink of the three palettes are shared with the other clips of this series. Colour values are in
  `references/layouts.md`. `--palette` overrides `clip.json`.

## Timing

All in seconds, in `clip.json` under `timing`; leave them out for the default beat (actions at 1.15, 2.85 and 4.55 s,
ticks 0.25 s later, the closing beat at 5.30 s, still from 5.72 s to 7.5 s).

| field | default | range | meaning |
|---|---|---|---|
| `first` | 1.15 | 0.5 to 3 | when the first action starts |
| `gap` | 1.7 | 1.2 to 2.4 | between one action and the next |
| `lead` | 0.25 | 0.1 to 0.6 | from an action to its tick |
| `trim` | 0.4 | 0.2 to 0.8 | how long the trimmer handles take to move |
| `toggle` | 0.3 | 0.1 to 0.5 | how long the switch takes |
| `coverFocus` | `"50% 50%"` | 0% to 100% | which part of the photo the cover box keeps |

The cover pick takes 0.3 s and the closing beat is fixed: it starts 0.5 s after the last tick and ends 0.92 s after it, and
the picture must then hold for at least 1.2 s, so `first + 2 x gap + lead` is at most 5.3. A value out of range, or a
beat that leaves less than 1.2 s of hold, stops the run and names the field.

## First run: what gets downloaded

1. `npm ci` in this folder installs HyperFrames 0.8.164 and puppeteer-core (about 120 MB, one minute on a normal link).
2. `node scripts/doctor.mjs`. On a machine that has never rendered with HyperFrames it fails at `render page 1920×1080`
   (`"ok": false`, exit code 1). That is expected: a desktop Chrome gives HyperFrames a smaller page than the frame
   (1920 x 993 for a 1080 p frame in Chrome 156), and every rendered frame would end in a black band. Fix it once with the
   browser HyperFrames brings itself, Chrome Headless Shell: a download of about 93 MB (193 MB unpacked, into `~/.cache/hyperframes/chrome`;
   about 20 seconds on a fast link, several minutes on a slow one). Run it with its output sent to a file:

       HYPERFRAMES_NO_TELEMETRY=1 DO_NOT_TRACK=1 node_modules/.bin/hyperframes browser ensure > browser-ensure.log 2>&1

   The redirect matters: when the output is not a terminal (an agent's shell, a CI log) the progress spinner writes tens of
   thousands of characters (82 KB in one measured run) instead of a few lines, and the command has no quiet switch. Do not print the file. The exit
   code (0 means done) and the next `node scripts/doctor.mjs`, which must now say `"ok": true` and exit 0, are what to check.
3. Nothing else is downloaded, and telemetry and update checks are switched off in every command the scripts run.
   There is no background removal and no footage in this clip, so nothing else needs installing.

## Workflow

1. In this folder run `npm ci`, then `node scripts/doctor.mjs`. It prints JSON and exits 0 when `"ok": true`, 1 when it is
   not. Fix any required item it marks as failing (`"required": true` and `"ok": false`) before going on (on a new machine the
   browser is the first: see First run). One item is always listed and is not required: `background removal (only for
   footage with a background)` says `"ok": false` until its runtime and model have been downloaded, and you can ignore it, because
   this clip has no footage to cut out.
2. Make a project folder and copy `examples/default/clip.json` (or `examples/vertical/clip.json`) into it. Edit the
   copy, the palette and the aspect, keeping the list and the phone in step. For your own photo, copy it beside
   `clip.json` and set `assets.cover`.
3. Render: `node scripts/run.mjs <projectFolder> --production`. The film is `<projectFolder>/clip-16x9.mp4` (or
   `clip-9x16.mp4`), 30 fps H.264. `--aspect` and `--palette` override the file; `--production` stops on any warning
   (copy that does not fit), which is what you want for anything you deliver.
4. Look at the five held moments (nothing done; cover set and row 1; clip trimmed and rows 1 and 2; switch on and all
   three rows, still a draft; Scheduled). `<projectFolder>/qa/holds.jpg` is a small overview: use it for the sequence and
   the layout. To check the words on the phone, open `<projectFolder>/qa/detail.jpg`: the phone cut out of the same five
   frames at the film's own pixel size, three across (nothing done, cover set, clip trimmed; then switch on, Scheduled).
   Check every word on the phone and in the list against `clip.json`, that the list and the phone agree, and that the photo
   is the one you meant.
5. Check the file: `node scripts/validate-video.mjs <projectFolder>/clip-16x9.mp4` (use `clip-9x16.mp4` for 9:16; exit 0
   means it passes: H.264, yuv420p, 30 fps, a supported canvas, no blank frame).
6. Write the hand-off note from the template under Output contract and save it as `<projectFolder>/handoff.txt`.

## Output contract

- `clip-<aspect>.mp4`: H.264, yuv420p, 30 fps, no audio track, 7.5 s (225 frames). 16:9 is 1920 x 1080 and 9:16 is
  1080 x 1920.
- One shot. Frame 0 shows the whole picture: the heading, three empty boxes, the phone with its status bar (time,
  signal, Wi-Fi, battery), the Draft tag, the chip Choose cover, the clip at its full length with the handles at the
  ends, the switch off and the Post button. Nothing enters or leaves; there is no title card, summary card or end card.
- The beat, with the default timing: the phone acts at 1.15 s (cover picked), 2.85 s (clip trimmed) and 4.55 s (schedule
  on), each over about 0.3 s (the trim 0.4 s) with an eased curve; each row ticks 0.25 s after its action (1.40, 3.10
  and 4.80 s). Closing beat: at 5.30 s the Draft tag becomes Scheduled; at 5.42 s the Post button swells and, at 5.54 s,
  turns into the scheduled state (the accent colour, the words in `buttonDone`); it has settled by 5.72 s. Nothing moves
  after 5.72 s: at least 1.2 s (1.78 s by default) of stillness to the last frame.
- Five held moments in this order: (1) nothing done yet; (2) the cover picked, row 1 ticked; (3) the clip trimmed to its
  new length, rows 1 and 2 ticked; (4) the switch on, all three rows ticked, the tag still Draft; (5) Scheduled: the tag
  and the button in their scheduled state.
- The words are the ones in `clip.json`; no other text and no logo appears. The only names on screen are the ones you write
  into the copy fields: the default clip names nobody. Text stays out of the outer 96 units of
  the 16:9 frame; in 9:16 nothing to be read lies within 200 px of the top or 340 px of the bottom; no frame is blank.
- Also: `build/` (the editable HyperFrames project), `qa/report.json`, `qa/holds.jpg` (overview) and `qa/detail.jpg` (the
  phone at full size), and the hand-off note `handoff.txt`.

### Hand-off note

Save it as `<projectFolder>/handoff.txt`, next to `clip.json`, and give the user its text with the film's path. Six lines:

    Film:   <path>/clip-<aspect>.mp4 (H.264, <width> x <height>, 30 fps, 7.5 s, no audio)
    Words:  heading "<title>"; steps "<1>" / "<2>" / "<3>"; phone: caption "<caption>", chip "<chip>" -> "<chipDone>",
            clip <before> -> <after>, schedule "<value>", button "<buttonDone>"
    Look:   <aspect>, palette <palette>, timing <defaults | the values you changed>
    Cover:  <the user's photo (file name) | the bundled photo: a placeholder, ask the user for their own>
    Checks: run.mjs --production <passed | the warnings>; validate-video.mjs <its output line>; list and phone agree <yes | what you changed>
    Open:   <what the user still has to decide or supply, or "none">

## Motion and layout

- `references/motion-spec.md`: every time, frame and curve; the sections and held moments; what to keep when you change
  the effect.
- `references/layouts.md`: canvases, boxes and type of the list and the phone in both aspects, fit rules, palettes.

Content changes in `clip.json`; motion changes in `effect/index.mjs`.

## Failure rules

- If the run or the validator fails, do not deliver the film. Fix the cause and render again.
- Copy that does not fit is a warning, and `--production` refuses it: shorten the line named in the message.
- The advice that the phone still shows the demo post (see "Keep the list and the phone in step") does not stop
  `--production`; act on it before you deliver.
- A timing out of range or a last tick too close to the end stops the run with the field name.
- When the run reports a browser that crops the page, follow its advice (`doctor.mjs`) before rendering.
- Use pictures and words you may use: your own product's name (in the copy fields) is yours; another company's, product's
  or model's name only if you have the right to it. Never someone else's logo, screen, footage or identity.

## Reference demo

The marketplace preview is rendered from `examples/default`: the heading Before you post, the rows Pick a cover frame,
Trim to the best part and Schedule for Saturday, and a phone with the post editor New post (caption Sunrise loop before
the town wakes, clip 0:42 trimmed to 0:28, schedule Sat 7:30 AM, the tag and the button ending as Scheduled and
Scheduled · Sat 7:30 AM), in the paper palette. The cover photograph, a road bicycle at dawn, was generated for this
skill; the phone and its words are made up for it.

---

From [SkillLoom](https://skillloom.dev) — see [Synchronized Action Checklist Motion Clip](https://skillloom.dev/skills/sl-synchronized-action-checklist-motion-clip) for the rendered preview and the verification score.
