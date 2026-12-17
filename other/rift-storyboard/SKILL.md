---
name: rift-storyboard
description: Develop a timed storyboard, shot list and asset plan for a motion brief or reference. Use when the deliverable is a production plan, animatic breakdown, or “buat storyboard”, rather than a final render.
---

# Rift Storyboard

For a new motion brief, check current and prior attachments, paths and relevant links. If the user has neither supplied a motion reference nor chosen original direction, ask in their language before designing. Offer a video URL, upload or path, or an original concept. A promised file is still pending. Wait for their answer. Reuse prior choices on revisions. Specific changes to an existing edit do not require a separate style reference.

## Build the shot map

Read the real product copy and UI flow. Preserve the requested outcome and one recognizable action from opening to payoff. A new feature, performance number or availability claim needs a source. When the user supplies a reference, inspect the actual moving image and measure boundaries. For a local video use these commands in a new work directory.

```sh
ffprobe -v error -select_streams v:0 -show_entries stream=width,height,avg_frame_rate,duration,nb_frames -of json reference.mp4
ffmpeg -n -v error -i reference.mp4 -vf "fps=2,scale=300:-2,tile=5x4:padding=3" survey-%03d.jpg
```

A survey can miss cuts. Inspect short moves at the source frame rate. Distinguish a pan inside one scene from a change of subject. Capture the first frame, contact, fastest movement and last frame of each transition. If the user chose original direction, establish timing around the actual demonstration and the time needed to read its labels.

## Deliver the board

Write a human-readable board and a machine-readable cue sheet if useful. For each shot give start time, end time, visible action, text, layers or asset names, camera target, transition into the next shot, and sound cue. Keep times measured in seconds and frame numbers zero-based. Include the object or movement that connects adjacent shots. Mark missing assets separately from confirmed ones.

Treat the end of an interval as exclusive. A shared transition consumes time only once. Check for gaps, duplicate frames, text clipped by the viewport, and any overshoot of the user's cap. If reducing a longer reference, state which beats were shortened and preserve the result on screen. Stop at the storyboard unless a production step is also requested.
