---
name: collage
description: Use when someone wants their video edited in the COLLAGE look ("edit my video in collage style", ransom-note letters, torn paper, tape, hand-drawn arrows, snappy overshoot, cream/kraft/ink with tomato, sun, sky and pink), on talking-head footage or a reel. Covers the full prompt-to-video workflow with the hosted ContentSkills tools, the theme `collage`, its 44 collage pieces and 5 picture effects (incl. text behind the head), placement around a presenter and the look rules.
---

# collage: the collage look (theme `collage`)
Hand-made magazine collage on a stepped 12 fps clock. Everything is code-drawn SVG (pieces) or Python (picture effects); no downloaded art.

## "Edit my video in collage style" (the whole job from one prompt)
Every `kind` below is `contentskills_start_job` `{"name", "kind", …}` followed by `contentskills_get_job` until it finishes.
1. Project: `contentskills_create_project` `{"name"}`. Upload the raw take to `raw/<file>` (`contentskills_create_upload_url`, PUT the bytes, `contentskills_complete_upload`). Cut it first: `{"kind": "cut", "raw": "raw/<file>", "list": true}` and read the numbered transcript in the `log`, then the same without `"list"`, with `"drop"` for false starts; then `{"kind": "footage"}` (finds the face, writes a starter storyboard). See the main skill (`make-video`) for the cut rules.
2. Read the words with `contentskills_get_words`. Split the speech into beats (a phrase each; the hook, each point or list item, any turn, the ask). Pick for each beat one collage piece that shows the idea (heading word, strike-and-replace, number, versus, bubble, checklist, lower third...). Not every beat needs one: keep breathers.
3. Build the storyboard from `template/build-storyboard.py` (`contentskills_get_skill_file` `{"id": "collage", "path": "template/build-storyboard.py"}`). It is the one thing here that runs on your side, because it only writes JSON: save it to a working folder with the words beside it as `words.json`, fill PLAN with `kw()`/`ov()` calls whose `start` is the word start time, run it, and save the `storyboard.json` it writes with `contentskills_save_storyboard` (pass the `revision` from `contentskills_get_project` as `expectedRevision`). Without a shell, write the same JSON by hand: the template shows every key. Set `"theme": "collage"`, `captions: column`, `captionPlacement: fixed` (the template does). Add one picture effect where it earns its place (e.g. `collage_text_behind` on the hook word; it renders in `make`, not live).
4. Fix every problem the save returns, then `{"kind": "sketch"}` and look: nothing on the speaker's face, nothing in the top 220 px or bottom 450 px safe zones. Send the `reviewUrl` the save returned and stop for approval. Not available in the hosted service: watching for the user's notes (`npm run watch`); when they come back, call `contentskills_list_notes` `{"name", "status": "open"}`.
5. After approval (only the user can approve, on the project page; there is no tool): `{"kind": "make"}`, unless their "Approve and make the video" button already started it. Not available in the hosted service: the GPU render (`render-gpu.bat`); the service's workers render. Fix every quality-check FAIL in the storyboard and make again; open `out/qa.png` from the job's `outputs`.
Never copy an earlier video's choices: each video gets visuals that match what that script says (the Library page's pieces show the style only).

## Source of truth
Colours and fonts live in ONE place, the theme's own settings (roles incl. paper, stone, clay, card, ink, crimson, sun, sky, pink), like the modern and editorial themes: read them, and the theme's rules, with `contentskills_get_theme` `{"slug": "collage"}`. The kit reads them, the python effects read them too. Pieces and effects use `C.<role>`, never a hex. The built-in theme cannot be edited from here; for the user's own colours on it, make their theme on top (`contentskills_create_theme` `{"slug", "extends": "collage", "title", "manifest"}`).

## Look (owner rules, all of them)
- Colours (tokens in the kit's `C`): cream #F3EADA ground, sand, kraft #C8A878, white #FFFDF8 cards, ink #2B2118, and the accents tomato #F2452D, sun #F6C23E, sky #3B6BF5, pink #FF9DB8. **Never green** (the owner hates it). One loud accent per beat; the rest stays cream/kraft/ink.
- Letters: ransom-note scraps, each letter on its own torn tile in a different paper and font (Anton, Montserrat, Instrument Serif italic, Inter, Barlow). Torn edges with white fibre rims, soft paper shadows, strips of translucent tape, hand-drawn circles/arrows/underlines.
- Motion: every element OVERSHOOTS (elastic spring, e = exp(-5.5u) cos(3.3 pi u)) and lands in <= 0.3 s; slides, whips and falls, never a plain fade. Jitter and boil on the 12 fps clock (`frame()` steps), exits are a fall (`fall()`), not a fade.
- No halftone dots (removed). No text on the presenter's face.

## Pieces (category `text`: `contentskills_list_library_items` `{"slug": "collage", "category": "text"}` gives each one's name and props)
- Headings and titles: collage-keyword (heading, top band), collage-title (cutaway), collage-stack (cutaway), collage-strike (word struck out, replaced), collage-burst, collage-wipe.
- Captions and lower third: collage-caption (word by word), collage-lower (strip under the speaker's chin, default name 'Your Name', y 1490).
- Callouts: sticker-label, arrow-note, circle-note, underline, bubble, thought, price-tag, flag-banner, pointer.
- Numbers and data: big-number, percent, meter, counter, bars, ranking, timeline, versus, quote, checklist, steps.
- Social: comment, follow, notifications, chat, phone, heart-burst, stars, polaroids, media (placeholder frame, cutaway).
- Decor: tape-frame, corner-scraps, torn-divider, marquee, ticker, confetti, scribble, doodles, bullets.
- Picture effects (category `effects`, they take props, rendered by `make`, not live): collage_cutout, collage_stopmotion, collage_scraps, collage_rip_reveal, **collage_text_behind** (ransom-note title BEHIND the speaker: `{"text": "POST|DAILY", "times": [0.2, 0.6], "y": 0.37}`; needs the person matte).
- Contract for a new piece: `export const meta, defaults, mount(el, props) -> {seek(t)}`, pure in t. Not available in the hosted service: adding a piece to the built-in collage theme and its `text/catalog.json`. Write it into the user's own theme that extends `collage` with `contentskills_save_piece` `{"slug", "category": "text", "itemId", "name", "description", "code"}` and set the storyboard's `"theme"` to that theme; a piece the theme does not have is a problem the save reports ("not in the storyboard theme"). Collage's own pieces build with the helpers in `_fx.js` (`spring`, `put`, `strip`, `planWord`/`makeWord` with `len`, `tapeStrip`, `handCircle`, `handArrow`, `fall`); read the skill `building-a-theme` for what a piece of your own may import.

## Placing them on a presenter (1080x1920)
- The speaker's face is about x 200-880, y 620-1400. Overlays live in the clear band y 232-600 above the speaker's head, or under the chin about y 1490. Anything bigger is a CUTAWAY (`"cutaway": true`, it hides the speaker).
- Storyboard: `"theme": "collage"`, `"captions": "column"`, `"captionPlacement": "fixed"`, `"autoSounds": false`, a soft `pop` on landings (gain -24). A keyword lands on the SPOKEN word: trigger at the word start (`contentskills_get_words`), never before or after.
- Build the storyboard from a generator (the template, run on your side, one per video): one overlay per beat, zooms on turns, `life` = overlay length so it falls away on time.

## Preview, check, render
- One piece: not available in the hosted service: the stage page that plays a single piece with your props. Put the piece in the storyboard and draw it with `{"kind": "frames", "mode": "moments", "seconds": [...]}`. For the user, the Library page of the web app (`/library`) shows the theme and its pieces.
- Storyboard first, owner approval, then `{"kind": "make"}`. Never render full videos just to judge an effect (stills, or a short `{"kind": "preview", "section"}` clip).
- GPU render and the Windows notes of the local version do not apply: rendering is the service's.
