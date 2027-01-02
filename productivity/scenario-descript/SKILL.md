---
name: scenario-descript
description: "Use when changing what a person says in an existing video on Scenario via MCP with Descript Lipsync: dubbing a talking clip into another language from a finished voice track, rewriting a line, fixing a take, or making someone sing, with the mouth redrawn and the rest of the clip kept. Keywords: Descript Lipsync 2.5, lip sync, dubbing, re-voice, sync mode, replace speech."
license: MIT
---

# Scenario Descript Lip Sync

## Overview

Descript Lipsync 2.5 takes a talking video and a finished voice track and returns the same video
with the mouth redrawn to match the new speech. The picture, the framing and the body stay. The
voice track replaces the clip's audio.

Use it for:

- dubbing a clip into another language when the translated voice track already exists;
- rewriting one line or fixing a take without a reshoot;
- making a person sing a supplied song or vocal.

It is the wrong instrument for these jobs:

- a talking video from one still: use an avatar member (`scenario-lipsync-avatars`);
- a script typed as text: it has no text field and no built-in voice, so make the speech first
  (`scenario-audio`);
- translation and dubbing in one run: use a video translation member (`scenario-lipsync-avatars`);
- animals, mascots and anthropomorphic characters: the provider says they often sync poorly.

Connection and the core loop: see the `scenario` skill in this repo. Other clip lip sync members,
and how to choose between them: `scenario-lipsync-avatars`. If a sibling skill named here is missing
from your available skills, load it with `skill_get` (Scenario MCP) or ask the user to install it
(https://github.com/scenario-labs/skills#install); unattended, proceed from tool schemas and flag
the gap.

Unattended, every billed call counts (drafts, comparisons, retries, `prompt_spark`): stay inside the
task's budget or count, else report the price and stop.

## Quick reference

At authoring time the model has three fields. Read `model_schema_get` for the live contract.

| Field      | Role                                                                                |
| ---------- | ----------------------------------------------------------------------------------- |
| `video`    | The speaker. One face visible, up to 10 minutes and 200 MB. Required.               |
| `audio`    | The new speech or song. It replaces the video's audio. Up to 10 minutes and 200 MB. |
| `syncMode` | What happens when the two lengths differ. Default `silence`.                        |

There is no prompt, no seed and no resolution setting. The result keeps the source clip's look.

`syncMode` decides the length of the result:

| Value     | Result lasts as long as | What fills the gap                                   |
| --------- | ----------------------- | ---------------------------------------------------- |
| `silence` | the longer input        | silence, or a bouncing video                         |
| `cut_off` | the shorter input       | nothing, the longer one is cut                       |
| `loop`    | the audio               | a shorter video repeats                              |
| `bounce`  | the audio               | a shorter video plays forward then backward          |
| `remap`   | the audio               | the video is sped up or slowed down, from 0.5x to 2x |

Cost follows the length of the result, and `video`, `audio` and `syncMode` all affect it: trim both
files to the seconds that matter, then `dry_run` the exact payload. Quote only the amount `dry_run`
returns, never one from memory.

## Worked example: re-voice one line

1. `search` with `target="models"`, `query="descript lipsync"`; take the live id (at authoring time
   `model_descript-lipsync-v2-5`). No hit: stop and report.
2. `model_schema_get` with that id.
3. Check the source clip: one person, face visible and at least 64 px tall, speaking or at rest.
4. Make the new voice track at the clip's length or close to it. Trim silence at both ends.
5. `upload_asset` each local file (see the `scenario` skill) for its asset id. Then read both
   durations with `asset_get`: they decide the `syncMode`.
6. `model_run` with `dry_run=true` and
   `{"video": "asset_v", "audio": "asset_a", "syncMode": "remap"}`. Unattended, run only inside a
   budget or count the task states; otherwise report the price and stop.
7. Repeat without `dry_run` and with `wait=false`, then `jobs_wait` on the job id, re-called with
   `pending_job_ids` until none remain, never a second `model_run`.
8. `asset_display` the result and watch the mouth on the plosives and the last second before
   delivering.

## Rules

- A real person's face or voice needs that person's consent. Unattended, when the task does not
  state it, stop and report.
- Keep one face in frame. The schema asks for one visible face: crop or cut a group shot first.
- Pick the `syncMode` for the gap you measured, not the one the brief describes.
  - To keep the clip's length and speed: `silence` when the voice track is shorter, `cut_off` when
    it is longer (the rest of the speech is lost).
  - A track a little shorter, when the clip may change: `cut_off` or `remap`.
  - A track much longer: `loop` or `bounce`, only when the footage tolerates repeating.
- `remap` changes the speed of the whole clip, so the person moves faster or slower. Keep the
  difference small and check the body motion.
- The new audio replaces the original track, music and effects included. Mix the bed back afterwards
  with `scenario-video-assembly`.
- The voice track can be in any language. Watch the result for mouth shapes that look off.
- To change the face or the look of the clip, use a video editing member (`scenario-video-editing`).

## Common mistakes

- Looking for a `prompt` or `text` field. There is none: pass a finished voice track.
- Leaving `syncMode` on `silence` by accident and getting a long silent tail when the audio is
  shorter.
- Sending a group shot or a face smaller than 64 px.
- Sending a ten minute file for a ten second fix on `silence`: the longer input sets the length and
  the price. Trim it, or use `cut_off`.
- Using it on a mascot or an animal and expecting a clean sync.
