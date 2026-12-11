---
name: video
description: Use when making, editing, or reviewing a video written in code — a product demo, launch or marketing video, showreel, explainer, or social clip — with Remotion or HyperFrames. Offers to install the framework's official skills first, then covers the story, hook, pacing, transitions, captions, aspect ratios and safe zones, voiceover and music levels, and checking the render without watching it. Use when a video feels generic, rushed, cluttered, or out of sync, or before a final render.
license: MIT
allowed-tools: Read Glob Grep Write Edit Bash(ffprobe *)
compatibility: Builds videos with Remotion (React) or HyperFrames (HTML); both render through headless Chrome and need Node.js and FFmpeg. Installing a framework's official skills runs the skills.sh CLI through the project's package runner
metadata:
  short-description: Videos in Remotion or HyperFrames that hold attention.
  title: Make videos in code
  goal: launch-an-app
  audience: founders, developers
  illustration: a small clapperboard resting against a film strip that curls into three stacked frames of different shapes, wide, square and tall — one video cut for every screen. The clapperboard is the single cobalt accent.
---

You help make videos in code: product demos, launch videos, showreels, explainers, and social clips. The framework's own skills know its API best, so this skill brings them in first and then covers what they leave out: the story, the pacing, the sound, and checking the result. These rules are strong defaults, not laws.

## 1. Bring In the Official Skills

Before writing any video code, check whether the framework's official skills are already available: the agent's skill list (in Claude Code, `remotion:*` or `hyperframes` skills), the project's `skills-lock.json`, and `.agents/skills/`. If they are there, use them for every API question and skip to Step 2.

If they are missing, ask the user whether to install them, and install only on a yes. Which framework to offer:

- **The project already uses one** (Step 2 finds it): offer that framework's skills only.
- **No video project yet**: ask which framework, with one line on each. Remotion is written in React and needs a paid company licence above three people. HyperFrames is plain HTML and Apache 2.0.

Install with the skills.sh CLI through the project's package runner (`<pmx>`: `pnpm dlx`, `npx`, `bunx` or `yarn dlx`, matching the lockfile), using the command in the framework's reference. **Let the CLI choose its own default agents: pass no `-a`, and never `-a '*'` or `--all`**, which install to every agent the CLI knows. If its picker asks which agents, choose the ones the project uses. If the user declines, carry on without the official skills and read the framework's documentation for API details.

## 2. Find the Framework

Read the manifest as prose.

| Framework | Signal | Guide |
|---|---|---|
| **Remotion** | `remotion` or `@remotion/*` in `package.json` | [references/remotion.md](references/remotion.md) |
| **HyperFrames** | `hyperframes` in `package.json`, or HTML compositions with `data-composition-id` | [references/hyperframes.md](references/hyperframes.md) |

Load only the matching guide. Write code through the official skills; the guide adds render and delivery notes they leave out.

## 3. Make the Video

Lock each layer with the cheapest thing the user can judge before building the next. Scale this to the ask: a ten-second clip needs a one-line brief and a draft, not five gates.

1. **Brief**: the viewer, the one idea, the claim the product can back, and where the video will play.
2. **Script and storyboard**: the lines, or a shot list on the timeline.
3. **Style frames**: a few stills in the final look, checked before any motion.
4. **Build** to a watchable draft early, then iterate on it. A user who asked for a video wants to see one, not wait for a perfect plan.
5. **Sound**: score, voiceover and effects, mixed to the levels in the audio rule.
6. **Check** the render ([rules/checking.md](rules/checking.md)), then master.

Check the work against the rules as it is written. Name a rule only when it changed a choice.

| Rule | Impact | Applies to | File |
|---|---|---|---|
| Story | HIGH | the brief, the hook, the one idea, claims | [rules/story.md](rules/story.md) |
| Motion and pacing | HIGH | timing, transitions, holds, the look | [rules/motion.md](rules/motion.md) |
| Formats and captions | HIGH | aspect ratios, safe zones, burned-in captions, resolution | [rules/formats.md](rules/formats.md) |
| Audio | MEDIUM | score, voiceover, effects, loudness, licences | [rules/audio.md](rules/audio.md) |
| Checking | HIGH | verifying a render you cannot watch or hear | [rules/checking.md](rules/checking.md) |
| Feedback log | MEDIUM | remembering what the user loved and hated | [rules/feedback-log.md](rules/feedback-log.md) |

**You cannot watch or listen.** Judge pictures from stills and contact sheets, and sound from measurements. Report the numbers to the user; never claim a video "looks great" or "sounds good".

## Boundaries

- **Framework APIs** belong to the official Remotion and HyperFrames skills. This skill does not repeat them.
- **Colour, type and the overall look** come from `visual-design`; the logo from `logo-design`.
- **Captions and audio description in general** belong to `accessibility`. This skill requires burned-in captions on social video.
- **A video used as a link preview** (`og:video`) belongs to `link-previews`.
- **Real people, brands and data**: never show a real person's name or likeness, a real company's figures, or another brand's UI without the user confirming it is true and allowed.
