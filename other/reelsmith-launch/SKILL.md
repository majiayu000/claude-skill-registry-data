---
name: reelsmith-launch
description: Direct a product launch, feature, teaser, explainer or brand video with Reelsmith, from a brief or a script, with or without footage. Covers the brief, the story, the concept, a beat table timed to the words and the music, sound placement and a 20-point review of the rendered frames. Use when the user wants a launch film, product video, promo, ad, teaser, logo sting or "Apple-style" video, even if they never say "launch".
---

# reelsmith-launch

Part of the `reelsmith` skill. Use it when the video sells or announces a product instead of a
creator talking. Reelsmith's tools still draw every pixel: you write the brief, the story and the
plan; you never write motion, styling or frame code.

Adapted from LaunchXD's directing method (https://github.com/rishabh21g/launchxd, MIT,
copyright (c) 2026 rishabh21g), rewritten for Reelsmith's tools and rules.

## 1. Brief (ten lines, before any tool)

Write it in your reply, not in a file the user did not ask for:

- The product in one sentence; who it is for; the one promise the video makes.
- What the product does, as input -> output.
- 3-5 features worth a beat.
- The format (table below) and the canvas (`9:16` for reels, `16:9` for a site or YouTube).
- The brand: logo file, colours, screenshots, recordings, a URL. Note what is missing.
- Each adjective the user wrote ("premium", "bold", "calm") and what it becomes: pace, caption
  preset, music mood, how much empty space.

**Ask for the real material first.** The product's own screenshots, recordings and logo beat
anything Reelsmith can draw. Never invent customer logos, numbers or testimonials; use the user's
data or clearly fictional demo data.

| Format          | Length               | Ending                                               |
| --------------- | -------------------- | ---------------------------------------------------- |
| Launch film     | 30-45 s, up to 60 s  | the name, at most 2.5 s; claim plus name ≤ 1/5 of it |
| Feature film    | 20-30 s              | as a launch film                                     |
| Feature update  | 8-20 s               | the name small with the CTA                          |
| Vertical teaser | 8-15 s               | the name and a date or CTA                           |
| Explainer       | 45-90 s (30 s short) | an end card of 3-4 s with the CTA                    |
| Brand film      | 25-50 s              | a quiet end card of 3-4 s                            |
| Logo sting      | 3-5 s                | the mark is the video                                |

## 2. Story and concept

**Story, five lines:** the person, their goal, the input, 4-7 connected actions, the changed
result. A viewer should be able to retell it in one sentence with "until", "then" or "so".

**Concept:** the form that tells the story. Weigh three by their first, middle and last frame and
strike any that needs material you do not have. The ones Reelsmith can carry today:

| Concept                   | How Reelsmith shows it                                                                               |
| ------------------------- | ---------------------------------------------------------------------------------------------------- |
| One task, start to finish | `device-frame` with the user's screenshots or recording, one per step; featured words name each step |
| One sentence              | `story` with a short script; one featured word per key noun; the last word is the name               |
| Before and after          | `before-after` or `versus` visual for the turn; `grade.ranges` change the look in the second act     |
| The number                | `stat-counter` or the hook's `count`; the figure is the spine; it lands as the claim                 |
| The case (3-5 lines)      | `short-list` building line by line, then the CTA                                                     |
| A conversation            | `quote-card` or `social-proof` comments; the last reply is the claim                                 |
| Montage on the beat       | the user's clips as `broll`, one a beat, cut on the music                                            |

Write it as: `Concept: <name>, because <story fact>; rejected: <a>, <b>`.

## 3. Beat table

One row per beat, timed from the words (`analyze` or `story` gives every word's time) and the
music's beats (`list_assets` gives each track's bpm and first beat; one beat is `60000 / bpm` ms):

| #   | Time (s) | Words | On screen (visual, featured word, camera) | Composition | Sound |
| --- | -------- | ----- | ----------------------------------------- | ----------- | ----- |

Rules for the table:

- **Pace.** A new beat every 0.8-2.2 s, mean 1.4-2.2 s. One thing first, held long enough to read,
  then a second, then many. A viewer can say what happened in every beat.
- **Frame 0 already shows the idea** and is moving; never a static title card.
- **Vary the frame.** Tag each row's composition (centred word, full-screen visual, product frame,
  list, big number); no two rows in a row share one.
- **One focal subject a beat** and one thing to read; interface one component, large enough to
  read on a phone.
- **No move more than twice** (the same visual template, the same camera accent).
- **Name the poster frame:** the one still that sells the video. Check it first after render.
- **The ending follows the format** (table above); never a fade to blank.

## 4. Sound

- **Music** enters with the first idea. Pick by mood and bpm from `list_assets`; say the size
  before `install_assets`. Land the main hit (the name, the reveal) on a beat; when one is close,
  move the reveal's words or the effect to that beat.
- **Few, dry effects** whose start lands on the visible event: a click on a press, a soft swoosh
  on a fast exit. Each one also has to be visible on screen.
- **Never** two effects on one frame, the same whoosh on two cuts in a row, or a sound effect on
  the ending (music only from the name on).
- **For a product film** skip chimes, dings, risers and trailer impacts: they read as cheap or
  exaggerated. They can still suit a creator's reel.
- **With a voice-over** the picture follows the voice and the music sits under it (Reelsmith ducks
  it). Reelsmith has no synthetic voice: ask the user for a recording and pass it to `story` as
  `voiceoverPath`. Without one, the words show as text at a reading pace and the music carries it.

## 5. Plan and render

Follow the style's planning guide (it arrives with `list_assets` and `story`), then:

1. `story` (no footage) or `analyze` (footage). For about 45 s from a short script, use `pace` 120.
2. Write the plan from the beat table: `style.slots.featured` for the big words, `visuals` for
   lists, numbers, product frames and the name, `camera.moves` for at most three accents,
   `grade.ranges` for at most two looks, `audio.music` and `audio.sfx` from section 4.
3. `plan_edit`; fix every error and every warning that is not explained by the material
   (no face and no mask are expected in story mode).
4. `render`, then section 6.

## 6. Review the rendered frames (20 points)

`look` at the poster frame, the middle of every beat, the first and last frame of every
full-screen visual, and every caption change. Score each point 0 or 1. **17-20:** hand it over.
**13-16:** fix the failing points with `revise` and render again. **12 or less:** rethink the
concept. One open bug (text cut by the frame, two texts on top of each other, an empty card, a
one-frame pop, a clipped digit) caps the score at 14.

| #   | Passes when                                                                                      |
| --- | ------------------------------------------------------------------------------------------------ |
| 1   | One clear subject in most frames; everything else supports it                                    |
| 2   | One thing to read a beat; text 30 px or more on a 1080 p frame                                   |
| 3   | No word, digit or product detail cut by the frame or its card                                    |
| 4   | Text is readable or absent: no ghosted or half-faded words behind a statement                    |
| 5   | Clean backgrounds: no banding; footage or the product, not a busy picture behind text            |
| 6   | One look across the video (one grade, one caption preset, one motion family)                     |
| 7   | Colour only with meaning; one accent                                                             |
| 8   | The product is real: the user's screens, names and data, readable at phone size                  |
| 9   | The name or logo is the user's real mark, unaltered                                              |
| 10  | Type: statements large, sentence case unless the preset decides, strong contrast with the ground |
| 11  | The story passes the one-sentence test; the payoff is visible                                    |
| 12  | Frame 0 has the idea and is already moving                                                       |
| 13  | Every change between beats carries the eye or is a hard cut on a beat                            |
| 14  | Nothing frozen with nothing to read (`OUTPUT_FROZEN`, `STATIC_STRETCH` explained or fixed)       |
| 15  | No move used more than twice; at most three camera accents                                       |
| 16  | Pace: mean beat 1.4-2.2 s; every beat can be retold                                              |
| 17  | Compositions vary: at least four kinds, no two in a row alike                                    |
| 18  | Each featured word, visual and effect lands within 0.1 s of its word or beat                     |
| 19  | The clearest result has time to register and makes sense with the sound off                      |
| 20  | The ending suits the format; the claim is readable for (words / 3 + 0.5) s                       |

Before handing over, answer in one line each: which frame is the poster; what is the video's one
material or picture; where is its contrast of scale; what is the story in one sentence.

## 7. Say what Reelsmith could not do

Some briefs ask for more than the tools draw today: a synthetic voice, stock footage of a scene,
the user's brand colours on Mural's cues, logo animations, 3D, custom transitions, or effects
such as light sweeps and bloom. Use the closest existing feature, and list each gap in the
hand-off with what would close it (the user's own file, or a feature request). Never write code or
make frames to fill a gap.

## What to hand back

- The video path, the brief, the beat table and the review score with the points that failed.
- What you checked, what you could not check (you hear no audio; say so), and the three changes
  you would make next.
