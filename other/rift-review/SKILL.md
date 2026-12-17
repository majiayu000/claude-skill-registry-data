---
name: rift-review
description: Review a supplied video export for decode errors, timing, audio level and visible motion issues. Use for pre-delivery video QA and “cek hasil render”. A single master is sufficient unless a comparison is requested.
---

# Rift Review

## Inspect an export

Find the actual master and any user-specified target frame rate, dimensions, duration cap or sound constraints. For a missing master ask for a file or path. Only a side-by-side match requires an additional reference. Resolve an explicitly supplied comparison reference from context or ask the user to provide the clip, URL or path. Never report comparative accuracy from one input.

Run the bundled local tool using Node.js 22+, FFmpeg and ffprobe. Use a fresh output directory.

```sh
node "$SKILL_DIR/scripts/review.mjs" "master.mp4" "check-01"
```

Open `sheet.jpg` and read `report.json`. Check the number of decoded streams, picture duration versus audio duration, average FPS and packet presentation intervals. For deliberate VFR do not treat every irregular interval as a failure. For constant-rate video compare the observed frame count to the requested duration multiplied by fps. Check for a trailing cut, text running into a mask, uneven holds and unwanted black frames. Extract full-resolution frames around questionable timestamps.

For sound, inspect the first-track loudness summary when present. A silent audio track and an absent track are different. Check actual content by listening where possible. A peak level cannot prove a music-free or voice-free export.

Summarize pass/fail findings with actual timestamps, severity and a specific correction. Distinguish measured errors from aesthetic judgments and disclose checks that could not run. Keep a review-only request read-only with respect to the master. If asked to repair, preserve the original, create a new version and rerun the checks.
