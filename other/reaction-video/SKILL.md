---
name: reaction-video
description: Make a short-form reaction video from 2-3 clips the user gives - a reaction hook (a face reacting), then the body or demo (a screen recording, b-roll), then an optional closing CTA clip - with a TikTok-style caption on the reaction ("wait the app does WHAT??" by default) that never covers the person's eyes, and export one 1080x1920 mp4. Triggers on "make a reaction video", "reaction hook then my demo", "stitch my reaction and screen recording", "UGC reaction hook", or a reaction clip (for example from VolumeReel) given with a recording.
---

# Reaction video

A short with no voice-over, in two or three beats, every change a hard cut:

| Beat | Clip | Words on screen |
|---|---|---|
| Reaction hook | the user's reaction clip (a face reacting, about 3 s) | the caption, above the head, in the TikTok font |
| Body / demo | the user's screen recording or b-roll, at its own speed | none |
| CTA (optional) | the user's closing clip | the CTA line, if they give one |

It is built by the `reaction-demo` template with `"look": "tiktok"`: the template joins the clips into one 1080x1920
picture, finds the face, puts the caption above the head, and the `ui/tiktok` kit draws it (TikTok Sans, white, thin
solid black outline, centred).

## 1. What you need from the user

- **The reaction clip** (required). A few seconds of one face reacting, with room above the head. If they have
  VolumeReel connected and ask for one, search it (`search_reactions` with the emotion), look at the poster frames,
  pick a face whose expression matches the caption and that has empty space above the head, and download it.
- **The body clip** (required): the screen recording or demo footage.
- **The CTA clip** (optional), and the CTA line to put on it (optional; for example "comment EDIT for the full setup!").
- **The caption**: what they give, or `wait the app does WHAT??`. Keep their casing. Split it into two lines of about
  equal length at a word break (`["wait the app", "does WHAT??"]`).

Ask only for what is missing. Do not invent a body or CTA clip.

## 2. Build it

1. `contentskills_create_project` `{"name"}` (lowercase, digits, hyphens; from the caption, e.g. `app-does-what`).
2. Upload each clip to `assets/` (`contentskills_create_upload_url` `{"name", "path": "assets/reaction.mp4",
   "contentType"}`, PUT the bytes, `contentskills_complete_upload`). Same for `assets/body.mp4` and `assets/cta.mp4`.
3. Start the template: `contentskills_start_job` `{"name", "kind": "template", "template": "reaction-demo", "spec": …}`
   with

   ```json
   {
     "look": "tiktok",
     "reaction": {"clip": "assets/reaction.mp4", "seconds": 2.9, "text": ["wait the app", "does WHAT??"]},
     "demo": [{"clip": "assets/body.mp4", "seconds": 7.9}],
     "cta": {"clip": "assets/cta.mp4", "text": "comment EDIT for the full setup!"}
   }
   ```

   - `reaction.seconds`: the reaction clip's length (at most about 3.5 s; it is cut there).
   - `demo[0].seconds`: the body clip's **own length**, so it plays at normal speed. Without it the template speeds a
     step up to 2.5 s. Give `start` / `end` only if the user wants part of it.
   - `cta`: leave out `clip` when there is no CTA clip; leave out `cta` entirely when there is neither clip nor line.
     A CTA line without a clip sits over the last 2.5 s of the body.
   - No `outcome`: this short has no "the result:" beat.
   - Wide (desktop) recordings are shown whole in a window on a dark backdrop; give `"crop"` around the part that
     matters, and `"fit": "fill"` if the crop is tall enough (see the template's README).

   Follow it with `contentskills_get_job` until it finishes. Its `log` says where everything landed, and warns when
   there was no room above the head (the caption then goes under the chin, still clear of the eyes).

## 3. Check the eyes, then ask for approval

1. `contentskills_start_job` `{"name", "kind": "frames", "mode": "scenes"}` and open the reaction frame.
2. Check, on the picture, not in your head:
   - the caption sits **above the head** (or under the chin): none of it on the eyes, brows or mouth;
   - it is below y 220 (the app's top bar) and fully inside the frame, both lines whole;
   - the CTA line is above y 1470 (the app's bottom bar).
   If the caption is too close to the eyes, save the storyboard with that overlay's `props.y` moved up (or
   `props.size` smaller) and draw the frame again.
3. Send the user the project page (`reviewUrl`) with one line per beat, and **stop**. Only the user approves, on that
   page ("Approve and make the video"). There is no tool for it.

## 4. Export

After they approve (`contentskills_get_project` shows `approval`), `contentskills_start_job` `{"name", "kind": "make"}`
(their button may have started it already: check `contentskills_get_job` or the project first, and never start a
second one). When it succeeds, get `out/cut.mp4` from the job's `outputs` (or `contentskills_list_files`
`{"name", "prefix": "out/cut.mp4"}`).

- With a shell: download it to `~/Downloads/<project name>.mp4` (add `-2`, `-3` … if that name is taken), check it with
  `ffprobe` (1080x1920, the expected length), and tell the user the file name.
- Without a shell: give the user the download link (it expires after an hour) and the file name to save it as.

Run the `quality-check` playbook on the finished video before calling it done.
