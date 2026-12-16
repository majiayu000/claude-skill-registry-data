---
name: design-inspiration
description: Research visual references and build a design moodboard from Awwwards, Pinterest (via Claude in Chrome), Behance, Dribbble, Fonts In Use and other design galleries, delivered as a self-contained local HTML moodboard (still images or looping video). Use this whenever the user asks for references, inspiration, a moodboard, "refs", "referências", visual direction, "what are others doing" for a screen, brand, landing page, app flow, typography, color or motion (e.g. animated logos), even if they don't say "moodboard" or name a source. Also use it when they share a Pinterest or Awwwards link and wants more like it.
---

# Design inspiration research

The job is to give a designer a curated board she can think with, not a dump of
search results. Fifteen well-chosen references, each with a sentence on what to
take from it, beat sixty thumbnails.

## 1. Pin down the brief

Before searching, know:

- **What it's for**: project, surface (landing page, app screen, brand, deck,
  motion), and for products with both a web and an app surface, both behaviors.
- **Mood words**: 3–5 adjectives ("warm, editorial, trustworthy, a bit playful").
- **Hard constraints**: existing brand colors or type, things to avoid.
- **Still or motion.**

Seed from any brand or project docs in the repo. If the request is still vague,
ask once, briefly. If she's away, infer from the project context and state your
assumptions at the top of the board (`assumptions` in the manifest).

## 2. Turn the brief into search angles

Designers search for *qualities*, not industries. Split the brief into 3–6
angles, each aimed at one attribute. Examples and the taste rules are in
`${CLAUDE_SKILL_DIR}/curation.md` § Angles. Mix in the literal industry query
once, mostly to see what to avoid.

## 3. Pick sources per angle

Read `${CLAUDE_SKILL_DIR}/sources/README.md` (which source for what, plus the
shared browser-extraction rules), then only the playbooks you'll use
(`${CLAUDE_SKILL_DIR}/sources/<source>.md`). Quick map:

| Source | Best for | Access |
|---|---|---|
| Awwwards | Full websites, layout, motion, award-level craft | Fetch / curl, no login |
| Pinterest | Mood, color, texture, photography, motion, broad visual direction | Claude in Chrome (the user's logged-in session) |
| Behance | Brand identities, motion branding case studies | Chrome, public |
| Dribbble | UI shots, polished logo reveals (leans commercial) | Chrome, public |
| Fonts In Use | Real-world typography pairings | Fetch / curl |
| Godly, Land-book, Lapa Ninja, Mobbin | Landing pages, app flows (Mobbin: check the local library first) | Chrome only |

Pinterest and the Chrome-only sources need the Claude in Chrome extension
connected. If it isn't, say so in one line and offer to walk through
`${CLAUDE_SKILL_DIR}/setup.md`; otherwise carry on with the fetchable sources
rather than stalling. Never get past a Cloudflare page, CAPTCHA or login wall;
that site is simply Chrome-only.

## 4. Gather wide, then look

Collect roughly 3× what you'll keep. Then **actually look at the images**: take a
screenshot in Chrome, or download the thumbnails and review them. Titles and
tags can't tell you whether something is beautiful or on-brief. Cut anything
generic, off-mood or near-duplicate. Keep 12–24.

Review many candidates at once on ffmpeg contact sheets, and motion as
filmstrips (a single frame is often blank or misleading). Commands and gotchas
are in `${CLAUDE_SKILL_DIR}/curation.md` § Looking.

## 5. Group and annotate

Group by what the reference teaches, not by source: "Type-led heroes", "Warm
neutrals with one accent", "Data shown softly". Two to five groups.

Each item gets a `why`: one concrete sentence about what to take from it.
- Weak: "Nice design."
- Good: "Oversized serif numerals make the rate the hero, so the UI around it can stay quiet."

Describe only motion you actually saw. Credit every item with its source URL
and, where known, the studio or author.

## 6. Build the board

Write a manifest JSON (schema in `${CLAUDE_SKILL_DIR}/manifest.md`), then run:

```bash
python3 ${CLAUDE_SKILL_DIR}/bin/build_moodboard.py manifest.json -o moodboard.html
```

The script downloads each image, downscales it with `sips`, embeds it as a
`data:` URI and writes one self-contained HTML file that works offline, so it
can be emailed or forwarded. Under the sandbox, pass the image hosts in
`allowed_domains` (for example `assets.awwwards.com`, `i.pinimg.com`,
`cdn.dribbble.com`). Local image paths work too.

For motion briefs (animated logos, transitions, micro-interactions), add a
`video` field (an mp4 path or URL) to each item. It embeds as a silent looping
clip, with `image` as its poster. Shrink clips first so the board stays small
enough to email (see `manifest.md` § Shrinking media). Note in the brief that
sound is stripped.

To check the board before handing it over, Chrome can't open `file://`. Serve it
with `python3 -m http.server <free port> --bind 127.0.0.1`, take a screenshot,
then stop the server.

Save the board next to the work it supports, for example the project's
`.design/` or `research/` folder. With no obvious home, use the moodboards folder the
user's CLAUDE.md or filing rules name, else `~/Documents/Resources/moodboards/<slug>/`. Keep the manifest beside the HTML so
the board can be rebuilt or extended. Never publish it as a hosted Artifact. Give
the user the path, the groups, how many picks, and anything you couldn't reach. If
other agents will use the board, point them at the manifest, never the HTML.

## Ground rules

- **Read only on her accounts.** On Pinterest, don't save pins, follow, create
  boards or comment unless she asks for that exact action.
- **Close the Chrome tabs you opened** when you're done.
- **Respect the sites.** Fetch at a human pace (a handful of pages per source),
  and don't loop through hundreds of pages.
- References are for inspiration. Attribute them, and don't present someone
  else's work as a template to copy wholesale.
