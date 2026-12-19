---
name: scenario-happywan-films
description: "Use when making a long single-pass video, short film, animation, or music video with Alibaba's HappyWan or HappyWan Prime on Scenario via MCP: 15 to 45 second multi-shot clips with native sound and dialogue, many reference images, a blockout or playblast as video reference, a song as audio reference, a person or vehicle swap by video edit, or reviewing a result for its known limits. Keywords: HappyWan, Happy Wan, long-form, R2V, V2V, timed shot script."
license: MIT
---

# Scenario HappyWan Films

## Overview

HappyWan generates up to 45 seconds in one pass, with sound, from text plus up to 50 reference
images, 10 videos, and 10 audio clips (caps at authoring time: read them off `model_schema_get`).
This skill is for long-format work on that family: short films, animation, and music videos written
as one timed script. It teaches the prompt that works, what each reference type controls, and the
limits to plan around. The older Wan members belong to the `scenario-wan` skill.

Every claim here comes from eleven films of 20 to 45 seconds and one 10 second test, made at
authoring time and each reviewed frame by frame.
[references/limitations.md](references/limitations.md) holds the evidence.

Connection and the core generation loop: see the `scenario` skill in this repo. Assembly and
lip-sync: `scenario-video`. Voices and music: `scenario-audio`. Reference images that hold a
character: `scenario-consistency`. If a sibling skill named here is missing from your available
skills, load it with `skill_get` (Scenario MCP) or ask the user to install it
(https://github.com/scenario-labs/skills#install); unattended, proceed from tool schemas and flag
the gap.

## Quick reference

Find the members with `search` (`target=models`, query "HappyWan"). Two shared one schema at
authoring time: a standard member, cheaper and slower, and Prime, faster and dearer.

| Need                           | Set                                                             |
| ------------------------------ | --------------------------------------------------------------- |
| New film from references       | `taskType: "reference"`, `referenceImages`, optional video      |
| Swap a person, vehicle or prop | `taskType: "edit"`, source in `referenceVideos`, one image      |
| Continue a clip                | `taskType: "extend"`; `duration` is the new part only           |
| Open or close on a still       | `image`, `endImage`; never together with any reference input    |
| Open on a still and keep refs  | no such payload: stage the still's composition in beat one      |
| Song as the soundtrack         | `referenceAudios`, and the prompt says to keep it exactly       |
| Camera and staging from previs | a blockout in `referenceVideos`, stand-ins named in the prompt  |
| Cheap test of a risky idea     | `resolution: "480P"`, a quarter of the 1080P price at authoring |

- Pass every reference list as an array, even for one asset.
- The prompt names inputs per type, in list order: Image 1, Video 1, Audio 1.
- A reference or source video is billed per second on top of the output. Images and audio are not.
- `edit` ignores `duration` and `aspectRatio`: the output follows the source.
- A job from text alone or from `image`/`endImage` runs as `auto`, whatever `taskType` says.
- `audio` is on by default and costs the same off: leave it on and script the sound in the prompt.
- Renders are long: 18 to 64 minutes on the standard member and 3 to 30 on Prime at authoring time.
  Re-call `jobs_wait` with `pending_job_ids` until the job ends. Never resubmit a job that is still
  running.
- Unattended, start billed work only inside a budget the task states. Otherwise report the `dry_run`
  price and stop. Never lower a stated resolution, length, or aspect to fit a budget: report the
  quotes and stop.
- A job that ends in failure may be relaunched once, on Prime, when its quote still fits the budget.

### How long, and with which member

- Aim for 15 to 30 seconds per generation. Clips of 20 and 30 seconds held their cast and props.
- A 10 second clip held its cast, but every beat landed 1 to 2 seconds early and left a 2.5 second
  hold. Under 15 seconds, give the last beat an action that fills it, or trim the hold afterwards.
- Both 45 second stories followed every beat but lost object permanence: openings vanished and
  returned, puppets changed places, copies of the heroine appeared.
- For a longer story, write two or three clips of 15 to 20 seconds on the same references and join
  them (`scenario-video`), or let a blockout video carry the staging: a 35 second film held up that
  way.
- Split into equal clips. Repeat the references block, the cast rule, and the light paragraph word
  for word in each, and open each clip on the state the last one ended on. Joined clips are untested
  here, so check the cut.
- A subject seen in more than one clip needs its own image: make one first (`scenario-consistency`).
  A subject described only in words is untested across clips.
- Pick Prime when the job must finish or carries a video plus audio references. On release day the
  standard member dropped several long jobs after 80 minutes or more.

### What each reference controls

- **Images**: identity, design, location, style, and readable text. Give each important subject its
  own image or a clear sheet. One to ten images worked; more is untested.
- **An image also fixes the medium.** A character supplied as a paper figure stayed paper inside an
  ink world and a watercolor world. To change medium, make one clip per medium with only that
  medium's references.
- **A blockout video**: camera path, cut points, and staging, shot for shot. Name each stand-in
  shape, say the shapes never appear, and say the video wins over the text.
- **A song**: kept as the soundtrack, sample-aligned, when the prompt asks for it exactly as it is.
  The singing did not lip-sync well. Plan on dance and cuts, not sung close-ups.
- **Voice clips**: not carried over in the one test (three speakers, Prime). The model spoke the
  lines in its own voices. Describe each voice in words, or dub afterwards (`scenario-audio`).

## Worked example: a 20 second scene with dialogue

1. `search` for the HappyWan members, then `model_schema_get` on the one chosen.
2. Make or gather one image per subject: the heroine, the second character with their set, the
   creature. Upload each: `upload_asset`, then `upload_asset_complete` (see the `scenario` skill).
3. Write the prompt as a shooting script. The limit was 25,000 characters at authoring time, and
   prompts of 1,700 to 7,600 characters were followed beat by beat.

```text
A 20-second scene from a live-action feature film. 35mm anamorphic lens, fine film grain.

The courier is the woman in Image 1: [face, hair, coat, skates]. Match Image 1 exactly in every shot. Add no new elements, parts, or accessories.
The clerk, his desk, and the checkerboard world are in Image 2: [description].
The fan bird is in Image 3: [description].

SHOT 1, 0-7s. It opens mid-action: the courier skates away from the camera across a flooded plain toward a stone doorway, facing the doorway. The camera races low behind her.
SHOT 2, 7-10s, cut. A wide view of the board world. She walks toward the distant desk.
SHOT 3, 10-20s, one take. A two-shot at the desk, the camera pushing slowly in.
The clerk says, in a dry, unhurried voice: "Oh, you are late."
The courier answers with a small smile: "I was waiting for the model release."

Light and grade: [palette, one accent color, what to avoid].
Sound: blades on water, then silence, clicking steps, the two lines in sync, a stamp. No music.
```

4. `model_run` with `dry_run: true` and these parameters, then report the price:

```json
{
  "prompt": "...",
  "taskType": "reference",
  "referenceImages": ["asset_heroine", "asset_clerk_and_world", "asset_bird"],
  "aspectRatio": "16:9",
  "duration": 20,
  "resolution": "1080P"
}
```

5. Run it with `wait: false`, then `jobs_wait` until no `pending_job_ids` remain.
6. `asset_download`, then review against the prompt with the checklist in
   [references/limitations.md](references/limitations.md). A person has to judge the sound.

The full prompt pattern, the three lock rules, and four prompts that ran:
[references/prompting.md](references/prompting.md) and
[references/examples.md](references/examples.md).

## Common mistakes

- Writing a 45 second story as one generation and expecting the cast to hold past second 30.
- Expecting a character to change medium with the world: the reference image decides it.
- Promising lip-sync to a supplied song, or exact voices from audio references.
- Hanging the story on a number changing on screen. A counter ticked up, but lives never dropped and
  a progress bar did not fill on cue. Add exact interface elements afterwards.
- Scripting an action the design cannot perform. A fox with no mouth or legs was told to speak and
  run: the model gave her a mouth, a nose, arms, and legs, though the prompt forbade each by name.
  Put the part in the reference image, or rewrite the action (a voice off screen, a slide instead of
  a run).
- Leaving a story element out of every reference. A door the location image lacked, described in
  words, gained a knob halfway. Make an image of it first.
- Leaving facing unstated. A robot flew forward through six doors with its eye toward the camera, so
  it entered each one backwards.
- Leaving the rider and vehicle setup to one mention. An edit showed the pilot on an open saddle
  outside and in a closed cockpit in close-ups kept from the source.
- Trusting a reference to stop additions. The model added ice spikes, struts, and extra copies of a
  person from a location image. Use the design lock in
  [references/prompting.md](references/prompting.md). In its one test it held the cast count and the
  set, and lost to actions the design lacked.
- Mixing `image` or `endImage` with reference inputs. `dry_run` still returns a quote for that
  payload, so a quote is not validation.
- Reading progress as a health signal: it reached about 85% early and stayed there on good and
  failed jobs alike.
- Calling a film done from a frame sheet. Voice, accent, lip-sync, and beat cuts need ears.
