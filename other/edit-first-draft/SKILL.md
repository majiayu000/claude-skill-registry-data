---
name: edit-first-draft
description: First-draft cut of a talking-head / screen-recording video in Borumi. Cuts mistakes, false starts, repeated words, filler, coughs, breaths and pauses using an audio scan (not the transcript alone), then sets canvas, layouts and screen crops/zooms/speed-ups/blurs. Step 1 of the long-form edit pipeline; music is the separate sound-design skill, and graphics and export the apply-graphics skill, both run after the author locks the cut. Needs the Borumi app and its MCP tools. Use when asked to "edit this video", "clean up the recording", "make a first draft/rough cut", or "cut the mistakes" on a Borumi project.
---

# Edit first draft (Borumi)

Works in any agent that has the Borumi MCP tools plus a shell with `ffmpeg` and Python 3 with `faster_whisper` and `numpy` (`pip install faster-whisper numpy`). Tool names below are the Borumi MCP tool names. `scripts/` is inside this skill folder.

Step 1 of the long-form edit pipeline: **this skill** -> the author reviews and locks the cut -> `sound-design` -> `apply-graphics` -> outside review -> final master. It needs the Borumi app (the editor everything here drives).

**The author's own details are not in this file.** If `~/.contentskills/longform-style.md` exists, read it first: their accounts, places and taste live there, and it wins over the defaults here. `longform-style.example.md` in this folder shows what goes in it.

## The one rule that matters

**Never decide cuts from Borumi's transcript or `detect_speech` alone.** They hide exactly the things that must be cut:

- The transcript collapses repeated words and false starts into one clean word ("Or ... Or", "it's ... it's", "So so" all read as a single word).
- Word timings are stretched over whatever sits between words, so a cough or breath is absorbed into the neighbouring word and no gap appears.
- `detect_speech` counts breaths, coughs and low noise as speech. It will report "no silence over 0.5s" on a recording full of pauses.

You cannot hear. So every cleanup pass is driven by the audio scan (step 2), and every cut point is checked against the loudness envelope before cutting.

## What the author wants cut, without being asked

1. Mistakes and sentences that make no sense when the whole transcript is read.
2. False starts and repeated words or phrases.
3. Filler: sentence-opening "Okay," / "Okay, so", stray "like", "so", "um". Keep an "Okay, so" only where it deliberately opens a new chapter.
4. Trailing phrases added after a sentence should have ended, and anything that does not simplify or progress the tutorial.
5. Coughs, loud breaths, background noise, any stretch without clear speech.
6. Pauses longer than 0.15s, tightened to about 0.1-0.15s. Exception: sentence endings, where the last word must finish completely, including its quiet tail (see "Sentence endings" in step 2).
7. Tiny clips under 1 second: usually false starts or leftovers from earlier cuts. Review every one.
8. Audio that bleeds in from a video playing on screen and lands mid-narration as a stray sentence.

If a cut is a real judgment call about content (not noise), ask once, briefly, and keep working on everything else.

## Workflow

Order: setup, cuts (steps 1-3, repeated until clean), then picture (steps 4-5), then hand over (step 6). Do all cuts before layouts; cuts move everything after them.

### 0. Setup
- `get_guides` once per connection, then `open_project` / `get_project_overview`.
- Every change goes in a transaction: `begin_project_edit` -> edits with `tx_id` -> `commit_project_edit`. Keep transactions small.
- The author often edits the project live at the same time. Expect `transaction_conflict`. On conflict: begin a new transaction, re-read timings, reapply. Never reuse timings from before a conflict. For any pass that needs the 3-minute audio scan, ask the author to pause editing first.
- **Canvas.** Read it with `get_project_overview` (slice `canvas`). If it differs from the following, set it with `update_canvas` (retrieve the `editing_canvas` guide first):
  - Video format: **Landscape 16:9** (preset `landscape`, 1920x1080). Not Vertical, not Fit screen.
  - Background (the default, which suits the psychedelic theme; the style file may name another): **Wallpaper**, dark navy with a pink/magenta wave (second in the first row of the Wallpaper tab), `wallpaper_id` `wallpaper-bpxl-wp001-02`. Not a gradient, flat colour or image.
  - This background shows wherever a layout leaves space, e.g. around the screen window in layout 2.

### 1. Content pass (transcript is fine for this)
Read the full transcript (`get_transcript`, mode `blocks`). Cut wrong takes, duplicated sentences, out-of-order pickup lines, rambling tails, filler openers. Use `trim_timeline` with `target` omitted so layouts and overlays ripple with the content.

### 2. Audio scan pass (required, never skip)
1. `export_audio` of the committed project to a scratch folder.
2. Run `scripts/audio_scan.py <mix.wav> <out.json>`. It transcribes locally with word timestamps (`small.en` on CPU, about 3 minutes for a 12-minute video; the first run downloads that model, about 500 MB, from Hugging Face, and the audio itself never leaves the computer) and measures loudness every 10ms. It prints:
   - repeated adjacent words and repeated word pairs,
   - isolated short sound bursts with quiet on both sides (stutters, clicks),
   - gaps of 0.3s or more between words, with peak and mean loudness relative to speech level,
   - near-silent runs of 0.26s or more,
   - words stretched over 0.9s and low-confidence words.

   Those two defaults (0.3s, 0.26s) catch the obvious pauses first. Once a scan at the defaults comes back clean, lower both thresholds in the script to 0.15s and run the final tightening pass.
3. Confirm the scan's duration equals the project duration. If not, the project changed: re-export.
4. Decide cuts:
   - **Quiet gaps** (mean loudness at or below about 0.5x speech level) longer than 0.15s: cut, leaving about 60ms after the previous word and about 60ms before the next.
   - **Sentence endings**: final words fade out quietly ("...video.", "...link."), and that fade reads as silence to a threshold. Where the gap follows the end of a sentence, start the cut only after the loudness envelope has stayed at the noise floor for at least 80ms past the last audible energy, and leave at least 120ms after the word. When in doubt, leave more. A slightly long pause after a sentence is fine; a clipped last word is not.
   - **Loud gaps** (mean above about 0.5x): could be a breath, a cough, or real words the local transcription dropped. Compare with Borumi's words for that range. If Borumi has words there, keep. If neither has words, it is noise: cut.
   - **Repeats**: print the 20ms loudness envelope around the spot next to both word lists. Identify each burst before cutting. Local word boundaries are sloppy by 100-300ms; cutting from them directly has clipped real words ("tool.", "it's") and left both copies in. Keep the clearer (usually louder, later) take, cut the other plus the pause between.
   - **Playback regions** (a video playing on screen): do not tighten pauses inside the played clip's own audio.
5. After `trim_timeline`, re-read the transcript at every repeat cut and read it as a sentence. Abort the transaction if a word went missing.
6. Re-export and re-run the scan until it comes back clean. One pass is not enough; each round of cuts exposes new boundaries.

### 3. Tiny-clip pass
`get_timeline` for the microphone layer, list every segment shorter than 1000ms, read the words in each. Delete wordless ones and false starts. Keep those that hold real words of the sentence. Repeat after any round of cuts, since cuts create slivers.

### 4. Layouts
Use only these three layouts. Do not invent others unless asked.

1. **Fullscreen screenshare + square camera.** Screen recording fills the whole frame, camera in a rounded-square bubble in the bottom-right corner (Borumi built-in "screen + square camera" preset). Default for any screenshare.
2. **Screenshare window + round camera.** Screen recording scaled down as a window on the left over the canvas background; camera in a small round bubble bottom-right, in its own column, not overlapping the screen. Size the screen window from the cropped screen's aspect ratio so nothing is cover-cropped. Use it in two cases:
   - the author walks through a list of steps viewers must follow: the steps text panel goes in the upper-right, above the camera (added by `apply-graphics`);
   - the camera bubble in layout 1 would cover something being read or clicked: switch to layout 2 for that stretch (no text panel needed).
3. **Fullscreen talking head.** Camera fills the frame, no screen.

When to use which:
- **The opening scene is always layout 3.** The raw screen recording never appears in the opener. Outcome previews in the intro are overlays on top of the talking head (added by `apply-graphics`).
- Layout 3 also whenever little is happening on screen: transitions between sections, feature lists spoken without a demo, recaps, outro. Aim for visual variety.
- Otherwise layout 1, dropping to layout 2 in the two cases above.

Rules:
- **Layout segments never cross a scene boundary.** A scene may hold several layout segments (e.g. screenshare, then talking head for a recap), but each starts and ends inside its scene, even when the next scene uses identical settings; the author tweaks layouts scene by scene. `trim_timeline` merges adjacent identical layouts when it ripples, so after every round of cuts re-read the layout layer against scene boundaries and split any layout that crosses one.
- Updating a layout replaces its whole definition; send every source you want visible.

### 5. Screen clips
- **Crop** browser tabs and the address bar off every screen clip (per-segment `crop`).
- **Zoom** in on each click target and on any text being read aloud, then zoom back out (screen zoom segments).
- **Speed up** waits: installs, page loads, the bot thinking (`set_segment_speed`). Never speed up narration.
- **Blur** anything sensitive for as long as it is visible: API keys, email addresses, private email contents, payment details (screen blur segments). Sensitive data is the only reason to blur.

### 6. Hand over
This skill stops at a clean cut with layouts and screen clips set. It adds no on-screen text, chapter cards, subscribe button or sound, and it does not export. When the scan is clean and layouts are in place, report (see below) and **stop**. The author reviews the cut in Borumi next: listens, fixes cuts and layouts, and locks it. Do not start `sound-design` or `apply-graphics` yourself; they run only after the author says the cut is reviewed and locked. In the report, tell the author that is the next step, and that music (`sound-design`), then graphics, loudness and export (`apply-graphics`) come after it.

## Reporting
- Say what was cut, grouped, with timestamps for anything that was a judgment call.
- Say plainly what was not verified. You did not listen to anything and saw only still frames; do not imply otherwise.
- If a first attempt went wrong and was corrected, say so and name the joints worth a listen.
- Never report "no coughs found" from transcript data.
