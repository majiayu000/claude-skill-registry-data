---
name: thumbnail-prompts
description: "Turn a YouTube video into 3 outlier-backed thumbnail concepts and paste-ready ChatGPT image prompts. Finds outlier thumbnails in adjacent niches (views >= 3x the channel's own median, public yt-dlp data), extracts the winning patterns, and adapts the best 3 to you: your real face, official tool logos, 0-4 words. Use for \"thumbnail\", \"thumbnail ideas\", \"thumbnail prompts\", \"make a thumbnail for this video\", \"ChatGPT thumbnail\"."
when_to_use: "You have a finished or planned YouTube video (file, title, transcript or upload notes) and want thumbnail options, especially prompts to generate in ChatGPT or another image model."
author: Johann (@johannships)
version: 1.1.0
---

# Thumbnail prompts

Give Claude your video. It finds thumbnails that beat their own channel's normal by 3x or more in neighbouring
niches, works out what they have in common, and writes 3 prompts you paste into ChatGPT with your own photo and
the official logos attached. Pairs with `youtube-title` (title first, then the thumbnail adds the second half of
the hook) and `thumbnail-generator` (when you want a pixel-exact 1280x720 built in code instead).

## Output (always all of this)

Run folder: `thumbs/<video-slug>/`

1. `OUTLIERS.md`: 8-13 outliers, each with views, channel median (n), multiple, URL, and a breakdown of what the
   thumbnail does (face position, size, expression; word count and the exact words; text treatment; logos;
   background; contrast device; price or number device).
2. A **Patterns** section: ranked by how often they appear, weighted by the multiple.
3. `PROMPTS.md`: 3 options, each = name, the outlier(s) it adapts with their multiples, why it fits this video,
   the paste-ready prompt in a code block, and the attachments list.
4. `logos/`: official logo files (SVG or high-res PNG from the brand's own site, press kit, or GitHub org avatar)
   for the tools named in the prompts.
5. Your pick in one line.

Reply with the 3 prompts in code blocks (copy-paste ready), the attachments to add, and the pick.

## Steps

### 1. Read the video (2 min)
Title, transcript (no transcript: run `use-local-whisper` on the file). Write down the promise, the audience
(business owner or creator), the named tools and brands, the money / "free" / catch angle, and the call to action.

### 2. Find outliers (5-10 min, a good job for a subagent)
Needs yt-dlp (`brew install yt-dlp` or `pip install yt-dlp`). Public data, no login.
```
python3 scripts/outliers.py thumbs/<slug> "query 1" "query 2" ... --per 15 --min 3
```
- 5-8 queries across adjacent niches, not just the exact title. For a video on free AI tools for business, for
  example: free AI tools, AI tools for business, self-hosted apps that replace subscriptions, open-source
  alternatives, tools that make you money, AI consultant.
- Outlier = views / median of the channel's 20 most recent long-form uploads. Keep >= 3x.
  Note small n, inflated medians (tutorial-heavy channels), and videos older than about 2 years.
- Prefer small and mid channels (their wins come from packaging, not audience). Flag big channels.
- The thumbnails saved in `refs/` are for study only. Never ship, trace or reuse another creator's image or face.

### 3. Break each thumbnail down (look at every image)
Then rank the patterns. What one run found (re-check every time, do not assume):
- Face + official app-logo tiles: 8 of 13, including the top 3 (24x to 33x).
- 0 to 4 words in 12 of 13. The tool count from the title almost never appears.
- A money or "free" token as the hook ("$0", "HOW IS THIS FREE?").
- Paid vs free contrast, or a crossed-out paid brand (red = paid/bad, green = free).
- One saturated accent (often yellow) on a neutral or dark background.

### 4. Pick 3 patterns that fit THIS video and write the prompts
Each prompt must:
- Start: `YouTube thumbnail, 1280x720, 16:9.`
- Use your attached real photo and say: `Keep my real face exactly; do not change my features.` Give position, size,
  expression and gaze (copy the outlier's face treatment, not its face).
- Always add the lighting line: `Bright soft key light on my face, subtle rim light separating me from the background, my face the brightest area of the image.`
- Name the exact 0-4 words in quotes, font weight, case, colour, box or no box.
- Name the attached official logos and say: `crisp and accurate, do not redraw them.`
- Background + the single contrast device.
- End: `High contrast, clean, no stickers, no badges, no extra text.`

Attachments for every prompt:
1. A sharp, well-lit photo of you from real footage (not an AI avatar). Pull 2-3 stills from your raw clips into
   `frames/` (`ffmpeg -ss <t> -i raw.mp4 -frames:v 1 frames/f1.jpg`) and offer the best.
2. The official logo files from `logos/` (image models mangle logos they draw themselves).

### 5. Optional: exact versions
For pixel-exact output (real face, real logos, crisp text), build it in code with `thumbnail-generator`: cutout,
logo tiles and text composited at 1280x720. Check every option at 168x94 and in a mock YouTube grid next to 2
competitor thumbnails; fix legibility once. Grade the face cutout brighter and warmer than the background.

## Rules (do not relax)
- Light the face so it stands out: bright, even key light, a rim light to separate it from the background, the face
  clearly brighter than everything behind it. Dark or muted background, one saturated accent, text with strong
  contrast against what sits behind it.
- Your real face only, never an AI clone.
- Official brand marks only. No floating pills, stickers, fake UI badges or starbursts.
- No "top / best / first" claims. Never imply a partnership with a brand you do not have.
- No fake prices or numbers: any $ figure must be true for the video ("$0" only if the tools really are free, and
  the catch is in the video).
- No client names or logos you are not cleared to show.
- Text 0-4 words. It must not repeat the title; it adds the second half of the hook.

## Copy-ready prompt template
```
YouTube thumbnail, 1280x720, 16:9. Use the attached photo of me: <position>, <size>, <expression>, <gaze>. Keep my real face exactly; do not change my features. Bright soft key light on my face, subtle rim light separating me from the background, my face the brightest area of the image. <Text position>: "<0-4 WORDS>" in <weight> <color> <case> sans-serif, <box or no box>. <Logo layout>: the attached official logos (<names>), crisp and accurate, do not redraw them. Background: <background>. <Contrast device>. High contrast, clean, no stickers, no badges, no extra text.
```
