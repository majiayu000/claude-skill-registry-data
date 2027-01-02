---
name: scenario-muse-video
description: "Use when generating or editing video with Meta Muse models on Scenario via MCP: text-to-video and image-to-video with native sound, spoken dialogue, narration and singing with lip sync, multi-shot scenes up to 30 s, talking animal or mascot characters, UGC-style clips, reference-to-video from up to 20 images and 5 voice or music clips, video-to-video edits that swap a character, object, season or weather. Keywords: Meta Muse Video 2, T2V, I2V, R2V, V2V, @Image1, @Audio1, @Video1."
license: MIT
---

# Scenario Muse Video

## Overview

Muse Video, Meta's video family on Scenario, has four members with one job each: text to video,
image to video, reference to video, and video to video. Every member renders 720p, 4 to 30 s, and
generates sound with the picture: dialogue, narration, singing, music and effects all come from the
prompt. There is no seed, no negative prompt, no resolution field, no mute switch, and one output
per run.

Discover members with `search` (`target="models"`, `query="muse video"`, `public=true`) and treat
`model_schema_get` as the contract. Connection and the core loop: see the `scenario` skill;
model-agnostic video work: the `scenario-video` skill; stills to animate or to use as references:
the `scenario-image` skill. If a sibling skill named here is missing from your available skills,
load it with `skill_get` (Scenario MCP) or ask the user to install it
(https://github.com/scenario-labs/skills#install); unattended, proceed from tool schemas and flag
the gap.

Unattended, every billed call counts (drafts, comparisons, retries, `prompt_spark`): stay inside the
task's budget or count, else report the price and stop.

## Quick reference

The job decides the member (input names from the live schema at authoring time):

| Job                                                 | Member             | Inputs that trigger it                                  |
| --------------------------------------------------- | ------------------ | ------------------------------------------------------- |
| Scene with sound from text, one or several shots    | Text to Video      | `prompt`                                                |
| Animate a still, starting exactly on it             | Image to Video     | `image` plus `prompt`                                   |
| Recurring characters, products, places, voices      | Reference to Video | `referenceImages` and/or `referenceAudio` plus `prompt` |
| Edit or restyle a clip: swap, season, weather, look | Video to Video     | `referenceVideos` plus `prompt`, optional images, audio |

Contract at authoring time:

| Field             | Text      | Image      | Reference | Video                            |
| ----------------- | --------- | ---------- | --------- | -------------------------------- |
| `duration`        | 4 to 30 s | 4 to 30 s  | 4 to 30 s | 4 to 30 s                        |
| `aspectRatio`     | def. 16:9 | def. empty | def. 16:9 | def. empty                       |
| `referenceImages` | none      | none       | up to 20  | up to 20                         |
| `referenceAudio`  | none      | none       | up to 5   | up to 5                          |
| `referenceVideos` | none      | none       | none      | 1 to 5, each 4 s+, 30 s in total |
| Prompt cap        | 32,000    | 31,964     | 32,000    | 32,000                           |

- The six ratios are 16:9, 9:16, 1:1, 4:3, 3:4 and 21:9. Empty means the supported ratio closest to
  the image or the first video.
- Reference audio: 60 s and 15 MB per clip, and only the first 30 s are used.
- Reference to Video needs at least one image or one audio clip: a prompt alone is rejected.
- `referenceImages`, `referenceAudio`, and `referenceVideos` are arrays, even for one asset: a bare
  value is ignored. `image` on Image to Video takes one asset id.
- `duration` defaults to 5 s.
- `duration` carries `cost_impact`, and on Video to Video each source second is billed too.
- At authoring time a 10 s clip took about 75 s and a 30 s clip about 2.5 min.

## Naming inputs in the prompt

Call each input by its tag, in the order added: `@Image1` to `@Image20`, `@Audio1` to `@Audio5`,
`@Video1` to `@Video5`. Say what each one brings, once:

- "the raccoon chef from @Image3, in the white headband and purple jacket": a character sheet or a
  clean render holds the design;
- "@Audio1 is her voice": a voice clip sets how a character speaks;
- "@Audio2 is the soundtrack; cut on its beats": a music track paces the edit;
- "Replace the cat in @Video1 with...": the source clip to edit.

An input passed without a role in the prompt is easily ignored. Repeat the visual traits that matter
(outfit, color, prop, small marks such as a badge) beside the tag: at authoring time four references
held three characters on model over 20 s with that wording.

## Prompting

Write the prompt like a short script: setting, action and camera, then each line of dialogue, then
the sound.

- **Dialogue.** Quote every line, name the speaker and the delivery:
  `The capybara, unimpressed, says dryly: "He thanks the rain every year."` At authoring time 18 of
  20 clips checked by transcript spoke their lines verbatim, Japanese and sung lyrics included.
- **Accents and languages.** Ask in words ("says in Portuguese-accented English"). Accents came out
  natural, close to native.
- **Shots.** Number them in one prompt ("Shot 1, medium shot... Shot 2, close-up..."). A 20 to 30 s
  clip holds a short scene, a trailer or a documentary beat with cuts.
- **Characters.** Anthropomorphic animals and mascots speak with good lip sync in any look: clay,
  felt puppet, pixel art, flat 2D, photoreal.
- **Style.** Name the medium and its motion ("stop-motion on twos"), the light and the lens.
- **Sound.** List ambience, effects and score after the dialogue. Leave 1 to 2 s after the last
  line. Quiet ambience under a spoken line came back near silent in two authoring-time runs (about
  -64 dB in the pauses): measure it (`ffmpeg -af volumedetect`), and when the brief needs it, lay an
  ambience track in the edit.
- **Image to Video.** The image is the first frame. Describe motion, camera and sound only, not the
  picture again. Lettering, pixel art and embroidery in the still held while the rest moved.
- **Video to Video.** Say what changes and what stays: motion, camera, timing, set. New narration or
  new lines can be written in the same prompt.

Observed strengths at authoring time, to lean on: consistency over a full 30 s clip with no frame
degradation; fast action without deformed bodies; a sharp 720p picture; objects receding into depth
stayed defined; strong handheld UGC and testimonial looks.

## What fails

- **Video to Video source ratio.** Sources that were not 16:9 or 9:16 failed with an internal error
  after about 15 s, three runs of three (21:9, 3:4 and 1:1). Feed 16:9 or 9:16 sources, resizing
  first (see `scenario-video-editing`), and leave `aspectRatio` empty.
- **Full restyles on Video to Video.** A clay clip asked to become 1990s cel animation stayed clay;
  a watercolor restyle came out partial. Character, object, material, season, weather and
  time-of-day changes took reliably.
- **Provider content checker.** A harmless weather edit was blocked. Rephrase the prompt once, then
  report; never resend the identical payload.
- **Short lines.** A one-line second speaker can be dropped, and a final short line can be clipped.
  Give minor speakers a full sentence, and leave a tail after the last line.

## Worked example: a three-character dialogue scene from references

1. `search` with `target="models"`, `query="muse video"`, `public=true`. Keep the reference member,
   e.g. `model_meta-muse-video-2-r2v` (a live hit at authoring time: re-discover each session). No
   hit: stop and report.
2. `model_schema_get` on it. Confirm the `referenceImages` and `referenceAudio` caps and the
   `duration` range.
3. Gather the set image and one clean render per character (see `scenario-image`), or `upload_asset`
   them (see the `scenario` skill).
4. `model_run` with `dry_run=true` and
   `parameters={"referenceImages": ["<set>", "<capybara>", "<raccoon>", "<walrus>"], "duration": 20, "aspectRatio": "16:9", "prompt": "Stop-motion plasticine animation of an awards gala, set and table exactly as in @Image1. Keep each design locked: the capybara shopkeeper from @Image2 in round spectacles and mustard cardigan, the raccoon chef from @Image3 in a white headband and purple jacket, the walrus dentist from @Image4 in a pale blue tunic. Shot 1, medium: the raccoon stands on its chair raising a golden ladle and says proudly: \"I'd like to thank the rain. Nobody eats ramen when it's sunny.\" Shot 2, close-up: the capybara sips champagne and says dryly: \"He thanks the rain every year.\" Shot 3, close-up: the walrus leans in and whispers: \"Has anyone checked his teeth?\" Shot 4, wide: confetti, tiny applause, the raccoon bows and falls off the chair. Stop-motion on twos, warm flash photography, light jazz and clinking glasses."}`.
   Unattended, run only inside a budget or count the task states; otherwise report the price and
   stop.
5. Run it with `wait=false`, then `jobs_wait` on the job id, re-called with `pending_job_ids` on
   timeout, never a second `model_run`.
6. Check the result (below). For a voice, add the clip as `referenceAudio` and write "the raccoon
   speaks with the voice of @Audio1".

More tested prompts, one per member, with what each showed:
[references/muse-video-prompts.md](references/muse-video-prompts.md).

## Check the result

Keep checks light: use what the job already returns, then one local look at the file.

- `asset_get` for duration and size: 720p, the ratio asked.
- `asset_download` the clip and extract its first and last frames: characters on model, lettering
  intact, no drift at the end.
- Dialogue, only when lines were scripted: a speech-to-text member (`recommend` with `audio2txt`)
  accepts the video directly. Compare the transcript to the quoted lines.
- Video to Video: the source and the result side by side, for the swap in every shot and the motion
  kept.

## When to pick this family, when to look elsewhere

Pick it for dialogue, narration and song generated with the picture, recurring characters held by
references, and instruction edits of 16:9 or 9:16 clips. Order candidates with `recommend`
(`capability` `txt2video`, `img2video` or `video2video`, plus the user's own words). Look elsewhere
when the request needs:

- more than 720p in one run (upscale after, or another family);
- an exact last frame, a seed, or a negative prompt;
- a clip longer than 30 s (chain clips: the last frame of one as the next `image`);
- an edit of a 21:9, 4:3, 3:4 or 1:1 source that cannot be resized first;
- a full art-style change of a whole clip;
- lip sync onto existing footage, or a given recording heard word for word: `recommend` with
  `audio2video`. Reference audio lends a voice to new lines.

## What you can control and keep consistent

- **First frame** (`image`, Image to Video): the clip starts exactly on it.
- **Characters, products, places** (`referenceImages`, up to 20): named `@ImageN` with their traits.
- **Voices and music** (`referenceAudio`, up to 5): a voice clip per character, a track for pacing.
- **Source motion** (`referenceVideos`): camera, timing and action kept through an edit.
- **Length and ratio** (`duration`, `aspectRatio`).

## Related skills

- `scenario-image`: stills, character sheets and first frames.
- `scenario-video-editing`: trim, resize to 16:9 or 9:16, and join clips.
- `scenario-video`: for what all video families share.

## Common mistakes

- Feeding Video to Video a 21:9, 4:3, 3:4 or 1:1 source. Resize to 16:9 or 9:16 first.
- Passing references without naming them in the prompt. Tag each one and say its role.
- Expecting a whole-clip art-style change from Video to Video. Swap subjects, seasons or weather.
- Writing dialogue without quotes or a speaker. Quote every line and name who says it.
- Ending the prompt on the last line. Leave a beat of sound after it.
- Promising a silent clip. There is no mute switch: strip the track from the file afterwards.
- Redescribing the still on Image to Video. Describe motion, camera and sound.
- Sending a lone reference as a bare value. Every reference field is an array.
- Re-running because `jobs_wait` timed out. Re-call it with `pending_job_ids`.
