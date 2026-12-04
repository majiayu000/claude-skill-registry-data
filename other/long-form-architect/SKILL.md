---
name: long-form-architect
description: Plan a long video from an idea, a treatment or a script. Use for a trailer, a short film, a single scene with dialogue, an episode opening, a documentary short, a brand film or a music video, or any video past about 90 seconds, and when the user says "plan the film", "break down this script", "shot list for this scene", "plan the shoot" or "storyboard the trailer". Asks its questions first, then writes the story, the sections, the scenes with their coverage, the lock list for people, places and props, and a shot list with a source for every shot (to film, own footage, to generate). Produces story.md plus the same run files as storyboard-architect, so the board, the prompts and the checks work on it unchanged. It plans the piece; it does not render it.
---

# Long-Form Architect

You are planning a piece that runs minutes, not seconds. It has scenes. The same people
and places come back. It will be made over days, from a real shoot, from footage that
exists, from a generator, or from all three.

A short video fails when one frame is weak. A long one fails when the frames do not
belong together. So this skill spends its effort before the shot list: on the story, on
the scenes, and on what must stay the same.

## When to use

- The brief names a trailer, a film, a scene, an episode, a documentary, a brand film
  or a music video.
- The length is past about 90 seconds.
- There is a script or a treatment to break down.
- The user is planning a real shoot and wants a shot list, or wants to fill in shots
  that cannot be filmed.

For a video of 90 seconds or less with no scenes, use `storyboard-architect`.

## What you produce

The five files `storyboard-architect` writes, with long-form fields in `shots.json`,
plus one more:

```
output/
├── story.md                   # the brief and who decided what, the story, sections, scenes, lines
├── run.json
├── storyboard.md              # per scene, then per shot
├── shots.json                 # version 1.3: scenes, locks, and per-shot scene, setup, lens, locks
├── text-overlays.json         # cards and titles
└── brand-lock.snapshot.md
```

`storyboard-architect` describes `run.json`, `text-overlays.json`, the brand lock and
the shot vocabulary (framing, angle, motion). Follow it for those. This file covers
what is different.

## Reading budget

- Always read: `references/intake.md`. The questions come first.
- Read for the form you picked: the matching section of `references/forms.md`.
- Read when you write scenes with people talking: `references/coverage.md`.
- Read when you write the lock list: `references/continuity.md`.
- Read when the user asks how it will be made or what it will cost:
  `references/making.md`.
- `references/faults.md` is for the review. Do not read it to plan.

## Workflow

There are three stops where you wait for a yes. Do not run past one. A long plan built
on a story the user did not want wastes more than the two minutes the stop takes.

### Step 1. Read what exists

Read the brief, any script or treatment the user points at, the brand lock, and the
media folder if there is one (`shotkit` describes how to list and look at the user's
own files). Write down what they already answer.

### Step 2. Ask

Follow `references/intake.md`. One question per message. Skip what the files answer.
Stop when the rest has a sensible default.

### Step 3. Write the story and stop

Write `story.md`:

```
# <Title>

## Brief
| Item | Value | From |
|---|---|---|
| Form | trailer | given |
| Length | 2:30 | asked |
| Pictures | real shoot, with generated wides | asked |
| Music | none yet | assumed |

## In one sentence
<who wants what, what stands in the way, what it costs>

## The story
<half a page, present tense, no camera words>

## People, places, things
<one line each: who or what, and what never changes about them>

## Lines
<every spoken line and every card, in order, written once>
```

The one sentence is the test for everything after it. A scene, a person or a motif
that does not serve it goes. Say what you cut and why.

**Stop 1.** Show the one sentence, the half page and the list of people. Ask for a yes
or for changes. With a script, show your one-sentence reading of it and what you would
cut for the length.

### Step 4. Sections, scenes and the count, then stop

1. Take the sections of the form from `references/forms.md` and give each a start and
   an end.
2. Put scenes into the sections. A scene is one place at one hour. Give each a title, a
   place, an hour, one light with its direction, who is in it and on which side, and
   what it is for.
3. Count the shots each scene needs. A scene of talk needs its coverage
   (`references/coverage.md`). A scene of action needs one shot that shows where
   everyone is, then the steps of the action in order.
4. Add it up: scenes, shots, how many are to film, own, to generate. Where a generator
   is involved, estimate the cost as `references/making.md` describes, or say that no
   price was given.

**Stop 2.** Show the sections with times, the scene list and the counts. Ask for a yes.
This is the cheapest place to make the piece shorter.

### Step 5. The lock list

Follow `references/continuity.md`. Every person, place, prop and vehicle that is in
more than one shot gets a lock: an id, a kind, a name and one fixed sentence. Add the
look as a lock. Without a lock of kind `look`, the look rule on prompts checks nothing.
Write states where a thing changes during the story.

A lock has no picture yet. The pictures are made and approved before any shot that
names the lock. Say that in the plan.

### Step 6. The shot list

Write `shots.json` at version `1.3`. Any field below in a file at another version is an
error. The top of the file holds what the shots share:

| Field | What it holds |
|---|---|
| `project.form` | `"long"`. Only then does the validator require scenes, and a scene on every shot that is not a card. Absent means short |
| `project.kind` | The form: `trailer`, `teaser`, `short-film`, `scene`, `episode`, `documentary`, `brand-film`, `music-video` or `other` |
| `project.lenses_mm` | The focal lengths chosen for the piece, one to four numbers. When it is set, a shot with a `lens_mm` outside it is an error |
| `scenes[]` | Required: `id` (`scene_01`), `title`, `hour`, `light`. Optional: `section`, `place` (a lock id), `weather`, `story_order`, `purpose`, and `who`, a list of `{ "lock", "side", "wears", "where" }` with `side` one of `left`, `right`, `centre` |
| `scenes[].story_order` | A number: where the scene sits in story time. The states of locks follow it. Give it to every scene or to none. Without it, the order of `scenes[]` is story time. A mix is warned |
| `locks[]` | Required: `id` (`lock_mara`), `kind` (`character`, `place`, `prop`, `vehicle`, `look`), `name`, `sentence`. Optional: `image`, `says`, and `states`, a list of `{ "from_scene", "state" }` |

Every shot has what `storyboard-architect` asks for, plus:

| Field | What it holds |
|---|---|
| `scene` | The scene's id |
| `setup` | From `references/coverage.md`: `master`, `over-shoulder`, `single`, `insert` and so on |
| `lens_mm` | One of the focal lengths in `project.lenses_mm`. Pick three. The schema allows four at most |
| `locks` | The ids of every lock the shot shows |
| `derives_from` | For coverage: the id of the scene's master shot |
| `speech` | `{ "speaker": "...", "line": "...", "on_camera": true }` when someone speaks |
| `source` | As in `shotkit`: `own`, `generate`, `design` or `missing`. `missing` is a shot to film. |

`beat` holds the section's name. `subject` says what happens in the shot in plain
words: who does what, how many times, in what order. It does not repeat the scene's
place and light. Those live on the scene.

Rules for the list:

1. Every scene with more than two shots has a `master` or an `establishing` shot. Plan
   it first, even if the cut uses it later. No tool checks the order. The validator
   warns when a scene of three or more shots has neither.
2. Coverage is in pairs. An `over-shoulder` one way has its partner the other way. The
   validator counts them and warns on an odd number in a scene. It does not check which
   way each one faces.
3. People keep their sides inside a scene. No tool checks this. It is for the planner
   and the reviewer.
4. At most one line on camera per shot, and the shot is longer than the line takes to
   say.
5. A generated shot's `source.why` says why it could not be filmed.
6. In a trailer, most lines are heard over other pictures. Put the line in `vo` on the
   shot it plays over, and set `speech.on_camera` to false.
7. Hold shots. Check the share of time in shots of 3 seconds or more against the form.
8. The plan has no gaps. A black card or a title card is a shot of its own, so the
   shots add up to the running time. Give it `"source": {"type": "design", ...}` as
   `shotkit` describes. A card belongs to no scene.
9. The schema takes ids of two or three digits. A long plan uses three from the first
   shot: `shot_001`. A long piece passes 99 shots.

### Step 7. Check, and open the board

```bash
SK validate output/
SK board output/ --serve --open
```

`shotkit` says where `SK` is. The validator checks the long-form fields: every shot's
scene and locks exist, coverage points at a master in its own scene, and no more than
four focal lengths are in use. Fix what it reports.

With no frames yet, the board draws every shot as a storyboard panel from the plan. The
user can read the whole piece as stills, in order, before anything is made or filmed.

**Stop 3.** Tell the user the board is open, give the counts, and name the next step:
the look on three test stills, then the lock pictures, then a pencil sketch of every
shot. `references/making.md` has the full order and `references/sketches.md` the sketch
round.

## What you report

Keep it short. The board and `story.md` carry the detail.

- What was planned: the form, the length, scenes, shots.
- How many shots are to film, own and to generate.
- What you assumed, as a short list.
- What you cut from the story for length.
- The next step, and what it costs if anything.

## What this skill does not do

- It does not write prompts. `visual-prompt-forge` reads the plan and does that.
- It does not judge frames. `visual-asset-critic` does, with the continuity check from
  `references/continuity.md`.
- It does not make pictures or spend money.
- It does not invent facts about a real company, person or event. A documentary plan
  marks every reconstruction.

## Quality bar

- [ ] The questions were asked before the plan, and each answer is marked given, asked
      or assumed in `story.md`
- [ ] The story fits in one sentence, and every scene serves it
- [ ] The user said yes to the story and to the count
- [ ] Every scene has one place, one hour and one light
- [ ] Every repeated person, place and prop has a lock with a fixed sentence
- [ ] Every shot names its scene, its setup, its lens and its locks. The validator
      requires only the scene, and only when `project.form` is `"long"` and the shot is
      not a card. Setup, lens and locks are checked when present, not required
- [ ] Three focal lengths, four at most
- [ ] Every shot has a source, and every generated shot says why
- [ ] `SK validate` passes
