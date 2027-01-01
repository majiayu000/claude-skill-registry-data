---
name: ui-video-showcase
description: Turn a section of a React website into a cinematic product video (MP4). The real section sits on a tilted 3D plane, a camera glides from part to part with depth of field, waits for each part's animation to finish, and renders frame-perfect at 1080p. Or it cuts a trailer, with steep close-ups and hard cuts on a beat. Use when the user asks for a product video, showcase video, promo clip, social video, trailer, teaser or launch video of their UI, wants to "record my section", "make a video of my hero / pricing / features / bento grid", or wants to film, animate a camera over, or export an MP4 of a page section.
---

# UI video showcase

Films a real React section: no screen recording, no video editor. The section is rendered on a
showcase page (`/?showcase=<id>`, dev only), a camera tours its parts, and `render.mjs` captures it
frame by frame on a fake clock, so the video is smooth and identical every time.

Skill folder: the folder this file is in (usually `~/.claude/skills/ui-video-showcase`), called `SKILL_DIR` below.

## Requirements

- A React project (Vite, Next.js, CRA…) with a dev server. Node.js 18+.
- Two dev packages: `playwright` (1.45 or later) and `ffmpeg-static`. The install script checks
  what the project already has and prints the command for what is missing (see step 1).

Limits: React web pages only (not native iOS/Android apps: say so and stop). Every video is 16:9,
1920×1080; there are no square or vertical videos yet. When the video will fill a space on a website,
tell the user that space should be 16:9.

In a team or client repo, the kit adds a kit folder, a render script, an npm script, a
`showcase.config.json` and possibly two devDependencies. Before installing, offer to work on a
separate branch.

## Workflow

### 1. Install the showcase kit (once per project)

1. From the project root: `node SKILL_DIR/scripts/install.mjs --dry-run`. It reports, as JSON (`--json` for the JSON alone):
   - the names it would use, picking free ones when the project already uses them: kit folder
     (`src/showcase`, else `src/ui-showcase`…), URL parameter (`?showcase=`, else `?ui-showcase=`…),
     window handle, render script, npm script (`render:video`, else `render:showcase`);
   - `choices`: every name it changed and what took the usual one;
   - `packages`: playwright and ffmpeg-static, reused when present; `installCommand` for the missing
     ones only, at a matching version (e.g. the same version as an existing `@playwright/test`).
   Tell the user every entry in `choices` in plain words ("this project already uses `?stage=`, so
   the video page is `?ui-showcase=`").
2. Run it without `--dry-run`. It copies the kit, `render.mjs`, adds the npm script, ignores the
   output folder in `.gitignore`, and writes `showcase.config.json` at the root: the one place the
   kit and `render.mjs` read the folder, parameter, handle and output folder from. A first
   install never replaces an existing file. Already installed? See "Updating a project" below.
3. Packages: if `installCommand` is not null, run it. Never upgrade an installed or pinned package
   without asking (if Playwright is older than 1.45, the report says so: ask). Then
   `npx playwright install chromium` (downloads the browser if needed; without `--only-shell`, which
   leaves out the one that can use the GPU).
4. Add the dev-only route at the app's entry, next to whatever the entry already renders. The install
   report prints these lines with the right paths:
   ```tsx
   import { lazy, StrictMode, Suspense } from 'react'
   import { showcaseIdFromUrl } from './showcase/route'

   const showcaseId = import.meta.env.DEV ? showcaseIdFromUrl() : null
   // Behind DEV too: production builds then don't even emit the showcase chunk.
   const Showcase = import.meta.env.DEV ? lazy(() => import('./showcase/Showcase')) : null

   createRoot(document.getElementById('root')!).render(
     <StrictMode>
       {showcaseId && Showcase ? (
         <Suspense>
           <Showcase id={showcaseId} />
         </Suspense>
       ) : (
         <App />
       )}
     </StrictMode>,
   )
   ```
   If the entry (or `App`) already has its own dev routes, keep them: put the showcase check first,
   and fall through to the existing tree otherwise. `showcaseIdFromUrl` reads the parameter name from
   `showcase.config.json`. Next.js: a dev-only client page (`'use client'`, render `<Showcase>` from
   `useEffect` state, `process.env.NODE_ENV === 'development'`) instead.
5. Typecheck. If TypeScript can't import `showcase.config.json` (older TS), add
   `"resolveJsonModule": true` to the tsconfig.

The kit has no example shot list: start one from `SKILL_DIR/templates/example.shots.ts`.

### 2. Choose targets and moments

Read the section. Decide what the camera visits and when it moves on
(details: `references/story-beats.md`):

- Card grids: wrap each card in `<ShowcaseSlot id="…">` and call `useShowcaseCard()?.storyDone()` at
  the end of the card's story. Off the showcase both are no-ops.
- One timeline (hero): call `useShowcase()?.moment('headline-in')` at key moments, or hold by duration.
  Most heroes start their timeline at once; on the showcase the camera only lands on the first part
  after the opening and a glide (`useShowcase().arrival`, e.g. 3.3s for Showcase). Set
  `section: { delay: 'arrival' }` and start the timeline after `useShowcase()?.delay ?? 0`, or open
  straight on the detail (`open: 'detail'`). See story-beats.md → Timelines.
- Targets can be any element (selector), a region, or a point: see `templates/showcase/types.ts` →
  `Target`. For regions, open `?showcase=<id>&debug=1`: it draws every target's box with its name
  and coordinates, and logs them.
- Play gates: hover or in-view gates read `useShowcasePlaying()` (null on the website). Code that
  uses an IntersectionObserver to start or pause (scripts too) uses `observeInView` or
  `useShowcaseInView` instead: on the showcase the camera zooms parts out of the window, and these
  count everything in the section as in view. See `references/pitfalls.md`.
- Timers that send signals must be cleared on unmount. The section mounts once before the showcase
  starts and again at every start; signals from a replaced mount are ignored.

### 3. Choose a camera style — ask first

Before writing a shot list, ask the user for a style, or propose one that suits the layout (e.g. "a
3-card row: Elegant from the left, or Bold from the right straight into the detail?"). Use the
presets' plain names. Then refine from their feedback.

- Grids (`order: 'auto'`): also ask where the camera starts; it decides the order of the tour.
- Heroes and timelines (`order: 'as-written'`): the timeline decides the order, so don't ask where to
  start. `start` then only sets which side the tilt comes from: ask "tilt in from the left or the
  right?" only if the style tilts noticeably, else skip it. Do ask whether to open on the full hero
  (flat) or straight on the first part.

- Presets: Elegant, Bold, Showcase, Spotlight, Trailer (`presets` in `templates/showcase/camera.ts`).
- **Trailer** is different: hard cuts on a beat, steep close-ups that never stop moving, a lens-like focus.
  Recommend it for product UI (dashboards, web apps, app screens), where every shot shows a part of one
  product, and for launches and teasers of one. On a bento or card grid, suggest Elegant, Bold or Showcase
  first: each card tells its own story and needs more time. That's a recommendation, not a limit: if the user
  asks for Trailer on a bento, just make it. Cuts come on time, not on signals: read `references/trailer.md`
  before writing its shot list. Ask about the pace (a cut every 1.6, 2.2 or 2.8 seconds, or a tempo to
  match) instead of where the camera starts.
- Knobs: zoom (wide/medium/close), tilt (subtle/medium/dramatic), movement (calm/normal/snappy),
  blur (off/soft/strong), start (left/right/top/bottom/centre or a corner), path
  (in-order/zig-zag/single), open and close (flat/detail).
- Free-form always works on top: "dramatic tilt but a bit less" → `tilt: ['dramatic', 0.8]`;
  "don't zoom in too far" → `zoom: ['close', 0.85]`; "start bottom left" → `start: 'bottom-left'`;
  one shot only → that step's `adjust`; anything else → `plan.edit`.

All numbers and how to plan a path: `references/camera.md`. Depth of field: `references/depth-of-field.md`.
Trailer: `references/trailer.md`.

### 4. Write the shot list

Create `<kit folder>/showcases/<id>.shots.ts` (from `SKILL_DIR/templates/example.shots.ts`) and
register it in `showcases/index.ts` with `defineShowcases({ … })`: Section, background, tone
(dark/light), worldWidth, targets, slots, plan, and for heroes `section` (delay, startAt). An id used
twice stops with an error naming it. Every setting is per showcase: never change a shared file to fix
one showcase.

### 5. Preview

Run the dev server and open `http://localhost:<port>/?showcase=<id>` (the parameter from
`showcase.config.json`; a 16:9 window looks like the video). The console logs each shot and signal,
and when the camera lands on the first part. Press R to replay. Check every target resolves (a warning
names any selector that matches nothing); `&debug=1` shows the boxes. For a Trailer, check only the
targets here, and judge the look on a draft render (step 6).

### 6. Render

Pick the preset from where the video will be shown; if the user hasn't said, ask:

- **Social media** (LinkedIn, Instagram, YouTube, Slack, decks): `social`; for **X**: `x`.
- **Their own website** (product page, landing page, docs): suggest `web`. It loops seamlessly by
  default (`--no-loop` to turn off), `--fps 30` for smaller files.

```bash
npm run render:video -- --showcase <id>                  # social, 60fps: recordings/showcase/<id>.mp4 + <id>-master.mp4
npm run render:video -- --showcase <id> --preset x       # 30fps for X: recordings/showcase/<id>-x.mp4
npm run render:video -- --showcase <id> --preset web     # recordings/showcase/<id>-web/: AV1 + MP4, 1080p + 720p, posters, embed
```

Use the npm script and output folder from `showcase.config.json` (the install may have picked
`render:showcase`). The dev server must be running (or add `--serve "npm run dev"`); pass `--url` if
it is not on `http://localhost:5173/`. `render.mjs` never replaces an existing video: it stops and
lists the files. Ask the user, then pass `--overwrite`, or `--name <other>` to keep both. The log
prints each shot's real length and when its signal came: use it to tune `estimate` values. Presets
and platforms: `references/encoding.md`. Tell the user where the files are. If something looks
wrong, read `references/pitfalls.md` before changing the showcase.

For `web`, preview the loop first at `/?showcase=<id>&loop=1`. After rendering, offer to place the
video on their site: copy the `<id>-web` folder into the public folder and use the generated
`<Id>Video.tsx` (React), or the `<video>` + `<script>` from `embed.html`.

**Larger master.** `--1440p` (social only) makes the master 2560×1440 at 60fps, `<id>-master-1440p.mp4`. Only when
the user asks for more than 1080p.

**Read the end of the log.** It names shadows Chrome cuts short and pictures that didn't load. For a shadow, see
"Soft shadows are cut short in close-ups" in `references/pitfalls.md`.

**Drafts.** `--draft` renders 1280×720 at 30fps (`<id>-draft.mp4`), and `--shot <n>` only one shot, from 1
(`--draft --shot 3` → `<id>-shot3-draft.mp4`). A new draft replaces the last one without asking; nothing
else is ever replaced. **Trailer videos: have the user review a draft render, not the browser.** Live
playback can be too heavy, and then it stutters or shows a shot late. After a change to one shot,
render only that shot.

## Good to know

**Interactions (an app screen being used).** The camera doesn't click or type. If the user wants an
interaction on video, build it to play by itself on the showcase only: a showcase-only component
(gated on `useShowcase()` being non-null) with a fake cursor that moves, taps and types through the
steps they name, on the fake clock (timers / CSS / WAAPI, no real input events). Report the end with
`storyDone()` or `moment()`. The website must not change.

**Watching a web render.** The `.mp4` files open in any player. To see the real behaviour (autoplay,
loop, pause off screen), serve the `<id>-web` folder over HTTP, e.g.
`npx serve recordings/showcase/<id>-web` (it supports Range requests, which Safari needs for video),
and give the user the `embed.html` link. Opening `embed.html` straight from disk (`file://`) can block
loading or seeking.

**Using the video in another project.** Render with `web` where the section lives. In the website
project, copy the `<id>-web` folder into its public folder and add `<Id>Video.tsx` (React) or the
`<video>` + `<script>` from `embed.html`, in place of the 16:9 placeholder the user points to. No kit
is needed in the website project.

**Updating a project (2.x).** Updating the skill doesn't touch the projects that use it: each has its own
copy of the kit. When a project's `showcase.config.json` exists but its kit is older (e.g. `presets.trailer`
is missing from `<kit folder>/camera.ts`), or the user asks for an update:

1. Make sure the kit folder and the render script are committed, or copy them: the update replaces both.
   Only `showcases/` (the shot lists) and `showcase.config.json` stay as they are.
2. Run `node SKILL_DIR/scripts/install.mjs --dry-run`: `notes` lists the files it would replace. Then run it
   without `--dry-run`. The entry route, slots and signals in the sections need no change.
3. If someone had changed a kit file (often `LEVELS` in `camera.ts`), `git diff` shows it: put it back.
4. Typecheck, and open one existing showcase to check it. Old videos stay where they are.

**Upgrading a project from 1.x.** The kit is now "showcase" (it was "stage"): run the install script
(it installs next to the old `src/stage/`, which it never touches), move the shot lists from
`src/stage/stages/` to `<kit folder>/showcases/` and register them with `defineShowcases`, rename in
sections: `StageSlot` → `ShowcaseSlot`, `useStage` → `useShowcase`, `useStageCard` →
`useShowcaseCard`, `useStagePlaying` → `useShowcasePlaying`, imports from the new folder. Replace the
`?stage=` entry route with the one above. Then delete `src/stage/` and the old `scripts/render.mjs`
(only after asking, if anything else might use them). `--stage` still works in `render.mjs`.

**Removing the kit** (when asked, e.g. at the end of client work): delete the kit folder,
`showcase.config.json`, the render script and its npm script (both named in that file), the
showcase route in the entry file, the `ShowcaseSlot` wrappers and `useShowcase` / `useShowcaseCard` /
`useShowcasePlaying` / `readFlat` calls in sections (put back the plain play gate and plain
`getBoundingClientRect` reads), `observeInView` / `useShowcaseInView` (back to a plain
IntersectionObserver), and the `playwright` and `ffmpeg-static` devDependencies only if the install
added them. Keep the videos unless told otherwise. Build afterwards to confirm nothing still imports
the kit.
