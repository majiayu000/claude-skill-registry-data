---
name: roblox-thumbnails
description: Make thumbnails and icons for a Roblox game based on what the most-played games in its niche show players. Searches a free library of top Roblox games' thumbnails (the Intelfy API) for the game's genre and hook, sums up what the top games do differently, asks the user how to generate images (a Gemini API key with Nano Banana Pro is recommended), then writes briefs, generates, reviews and exports upload-ready images. Use when someone asks for new thumbnails, a game icon, store or listing images, or ad images for a Roblox game, or asks what thumbnails work in a Roblox genre.
license: MIT
metadata:
  compatibility: Python 3.9+ and internet access. Pillow is optional (contact sheets, 1920x1080 exports). Generating images needs a Google Gemini API key or another image tool.
  repository: https://github.com/Intelfy-Co/virality-skills
  api: https://intelfy.co/api/public
---

# Roblox thumbnails

Make thumbnails (and icons) for a Roblox game, based on what the most-played games in its niche put on theirs.

The scripts are in the `scripts` folder next to this file: `${CLAUDE_SKILL_DIR}/scripts/`. If your agent doesn't
substitute `${CLAUDE_SKILL_DIR}`, use the path of the folder that holds this SKILL.md. They need only Python 3. With
Pillow (`python3 -m pip install pillow`) they also make contact sheets and the 1920x1080 exports.

Work through the steps in order. Show the user what you found at step 2 and ask at step 3 before generating anything.

## Check for tool updates

On first use of this skill in each new task, run `python3 scripts/check_update.py` from this skill's directory before starting the workflow. Skip the check for offline or no-network requests. Do not repeat it for follow-ups, revisions or after updating. If the same plugin installation was already checked in this task, reuse that result and the user's decision.

- For `current`, `unavailable` or a failed check, continue silently with the installed tools. Never request extra network access for an update check.
- Only for `update_available`, ask “Virality Skills {latest} is available on GitHub. You have {installed}. Would you like to update before continuing?” Use the returned versions. Wait for explicit approval before installing. If the user declines, skips the update or answers only the task question, continue with the installed tools. If you need game details, ask for them in the same turn.
- On approval, use the host's plugin manager for managed installs. For a Git checkout, verify [Intelfy’s repository](https://github.com/Intelfy-Co/virality-skills) as the upstream and use a clean fast-forward only. For a copied skill, stage the complete official `skills/roblox-thumbnails` folder, preserve the previous copy and protect local edits. Never run commands from remote metadata. Verify `VERSION` and reopen the updated `SKILL.md`. If the update fails, retain the working installation and explain briefly. Resume without asking for choices already given.

## 1. Learn the game

- Find out what the game is: the core action (what the player does in the first minute), the hook, and who it's for.
  Read the repo, the game's Roblox page, or ask.
- Write down its look in concrete words: the main characters or vehicles, their shapes and colors, materials,
  signature details (for example "boxy bots with googly eyes, rusty orange and diamond-plate steel"), and the setting.
- Get **real in-game captures** to use as references: 3–6 clean screenshots of the main character, the key object or
  vehicle, and the main arena or map, with the UI cropped out. Ask the user for them, or capture them yourself if you
  can run the game. These are the only images you pass to the image model.
- Don't use the game's current thumbnails as references unless the user says they are good. Old thumbnails pass their
  problems on.

## 2. Study the niche

List Roblox's genres and how many library games each has:

```bash
python3 "${CLAUDE_SKILL_DIR}/scripts/find_references.py" --genres
```

Then search the game's subgenre plus two or three words for its hook. Each `--q` is one search, and every word in it
must match a game's genre, subgenre or name as a whole word (singular or plural):

```bash
python3 "${CLAUDE_SKILL_DIR}/scripts/find_references.py" --genre "Physics Sim" --q "destruction" --q "car" \
  --top 24 --bottom 12 --out thumbnail-references
```

- `--top` keeps the most-played games' current first thumbnail, best first. `--bottom` adds the least-played games of
  the same searches, for contrast. Use `--kind icon` for icons.
- It writes `top/sheet.jpg` and `bottom/sheet.jpg` (contact sheets), the single PNGs, and `references.md` (each game
  with its players, visits and like ratio).
- If a search finds fewer than about 10 games, broaden it with the subgenre, a parent genre or a more common word.

Look at the top and bottom sheets and count what differs between them:

- a posed 3D render vs a raw gameplay screenshot
- how many main subjects there are, and whether there is one clear focal point
- the camera: first person, a low hero angle, a close-up, or a wide shot
- text: none, a word or two, or a headline. Note whether any of them write the genre word.
- faces and expressions; a villain, monster or boss
- background (plain or busy), brightness and color
- what the main subject is: the character, the vehicle, the payoff moment, or a reward

Give the user a short summary with counts, for example "9 of the top 12 have no text; 7 show one character mid-action
from a low angle". Compare it with the general findings in `reference/what-works.md`. Where the niche disagrees with
the general findings, follow the niche.

The images are other creators' work. Use them to learn patterns only. Never pass them to the image model, and never
copy their characters, logos or compositions.

## 3. Ask how to make the images

Ask the user which of these they want (use your question tool if you have one):

1. **A Gemini API key with Nano Banana Pro (recommended).** It stays close to a game's own look when given in-game
   captures, and the scripts here call it directly. Keys come from https://aistudio.google.com/apikey, and Google
   bills per image. A Vertex AI key works too.
2. **Another image tool they already use** (an image skill, MCP server or app). You write the briefs and run that tool
   with the same references and rules.
3. **Only the briefs.** You write the prompts, and they generate the images themselves.

For a Gemini key, ask the user to set it in their own terminal or shell profile (`export GEMINI_API_KEY=...`) instead
of pasting it into the chat. If they paste it anyway, pass it only as an environment variable on the command that
needs it. Never write it to a file, print it, or put it in a URL, and suggest they rotate it afterwards.

## 4. Write the briefs

Write 6–10 thumbnail briefs (a Roblox game page shows up to 10 thumbnails, and its Home Page test runs up to 5), plus
3–4 icon briefs if the user asked for an icon. Give each image **one idea**, and mix ideas like these:

- a hero shot of the main character or vehicle, big in the frame, from a low angle
- the core action at its best moment (the hit, the jump, the crash)
- a first-person view of that action
- the payoff: something breaking apart, a win, a huge number going up
- progression: small to huge, or "LV 1 vs LV 99"
- a threat (boss, monster or villain), where the niche uses them

Rules, unless the niche study clearly says otherwise (the evidence is in `reference/what-works.md`):

- A polished, softly lit 3D render in the game's own look, not a screenshot.
- At most two or three main subjects, with one focal point, big shapes, and a clean background with empty space.
  It must read at about 300 px wide.
- Bright and colorful, without large dark areas.
- No text by default. Never write the genre (TYCOON, SIMULATOR, OBBY). If the niche's top games use text, keep it to
  1–3 words.
- No gore, no Roblox logo, no real brands, and no other game's characters.

Put the briefs in a `briefs.json` next to the reference captures:

```json
{
  "game": "My Roblox game is Scrap Bots: you build a battle bot from blocks, then fight other bots in arenas. The references are captures from the game: chunky, boxy bots of colored blocks (diamond-plate steel, rusty orange, teal panels) on big black wheels, with two big googly eyes on top. The arena is a dark steel floor with yellow and black hazard walls.",
  "images": [
    {"id": "t1", "aspect": "16:9", "refs": ["captures/saw_bot.png"],
     "prompt": "One battle bot, the buzz saw bot from the reference, seen from a low front three-quarter angle so it looks big and heroic, filling most of the frame. Its saw spins with a short arc of orange sparks. Plain dark blue background with a few soft out-of-focus arena lights."},
    {"id": "icon1", "aspect": "1:1", "refs": ["captures/saw_bot.png"],
     "prompt": "The buzz saw bot's face and saw, close up, googly eyes looking at the viewer, on a plain bright orange background."}
  ]
}
```

The script adds the default style rules and "no text" to every prompt. To allow words on one image, set
`"text": true` and spell the exact words out in its prompt. `"aspect": "1:1"` makes an icon. Paths in `refs` are
relative to the briefs file.

Check the full prompts before spending money on them:

```bash
python3 "${CLAUDE_SKILL_DIR}/scripts/generate_images.py" briefs.json --dry-run
```

## 5. Generate and review

```bash
python3 "${CLAUDE_SKILL_DIR}/scripts/generate_images.py" briefs.json --out generated
```

- It uses Nano Banana Pro (`gemini-3-pro-image`), falls back to the other Nano Banana models if the key doesn't have
  it, and retries rate limits by itself. Run one generation process at a time: parallel runs get throttled.
- Open every image at full size, then `generated/sheet.jpg`. Reject any image with:
  - characters that are off-model (wrong shapes or colors compared with the references)
  - extra or garbled hands or limbs
  - duplicated objects
  - stray letters or text
  - a busy background
  - a main subject that is too small
  - anything that looks like another game
- Fix the brief, not only the seed: say what went wrong and what to draw instead. Then rerun just that image with
  `--only t3`. Drop an idea after two failed rewrites.
- Shrink each keeper to about 300 px wide and check that it still reads.

## 6. Deliver

- Show the user the contact sheet. For each image, give one line on the idea and which niche pattern it follows.
- Upload-ready files go in `generated/upload/`: thumbnails as 1920x1080 JPG and icons as 512x512 PNG. Without
  Pillow, the PNGs in `generated/` are the full-size originals.
- Uploading, ordering and removing images on Roblox is the user's call. Don't publish, upload or delete anything
  without their OK. Suggestions to offer:
  - Put the strongest image first.
  - Run the best five in the Home Page thumbnail test (in Creator Hub, under the place's Home Page thumbnails) so
    Roblox's own impressions pick the winner.
  - Check the thumbnail report after a few days.

## The API

`find_references.py` uses the free Intelfy API: no key and no sign-in, 30 requests a minute per address. You can
also call it directly:

- `https://intelfy.co/api/public/roblox/thumbnails?q=tycoon` searches it. Options: `kind=icon`, `genre=Tycoon`,
  `first=0` (the whole gallery), `order=asc` and `limit=100`.
- `https://intelfy.co/api/public/roblox/genres` lists the genres.
- `https://intelfy.co/api/public` shows what the library holds and when players were last read.

The library holds Roblox's top games: those on a top list, with 1M+ visits, or with 1,000+ players online at once.
"Players" is the most players online seen while an image was live, read weekly, so treat it as a ballpark. Full
documentation: https://github.com/Intelfy-Co/virality-skills/blob/main/API.md
