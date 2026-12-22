---
name: apply-graphics
description: Graphics pass for a long-form Borumi video whose cut is locked, then the final export. Plans a visual for every stretch (real clips, painted fal clips, framework graphics, keyword text), applies the psychedelic blacklight theme from the ContentSkills library (chapter cards, lists, keyword text, intro wipe, subscribe button), mixes side-by-side, full-screen and corner layouts, runs an outside review pass, and masters to -14 LUFS. Step 3 of the long-form edit pipeline, after edit-first-draft and sound-design. Needs the Borumi app and its MCP tools; painted clips need a fal.ai account (paid). Use when asked to "add the graphics", "add chapter markers / text", "restyle the graphics", "change the theme", or "export the video" on a Borumi project.
---

# Apply graphics (Borumi)

Step 3 of the long-form edit pipeline: `edit-first-draft` -> the author locks the cut -> `sound-design` -> **this skill** -> outside review -> final master. `edit-first-draft` cuts the recording and sets canvas, layouts and screen clips; `sound-design` adds music and transitions; this skill adds everything the viewer sees on top, and exports. It can be re-run on its own whenever the style or the text changes.

Works in any agent that has the Borumi MCP tools plus a shell with `ffmpeg`. Tool names below are the Borumi MCP tool names. `<repo>` is wherever the ContentSkills repository is checked out; the theme is `<repo>/library/themes/psychedelic/` (called `<theme>/` below); `compositions/` and `scripts/` are inside this skill folder. Borumi needs absolute paths: expand `~` and `<repo>` before passing a path to `composition_source` or `import_media`.

**What it needs that costs money or an account:** the Borumi app (the editor everything here drives); a fal.ai account for painted clips and upscaling (optional, and ask before every spend); whatever the author uses for the outside review pass. Music is the `sound-design` skill's job.

**The author's own details are not in this file.** If `~/.contentskills/longform-style.md` exists, read it first: it holds their accounts, where the final file is uploaded, where their own graphics kit lives, and their own taste. Where it disagrees with a default here, it wins. `edit-first-draft/longform-style.example.md` shows what goes in it. The rules below are one author's taste, written down after several review rounds on real videos: treat them as strong defaults.

## Before starting

- **The cut must be reviewed and locked by the author.** The order is: `edit-first-draft` -> the author reviews the cut in Borumi, fixes what they want and locks it -> this skill -> the author polishes graphics -> export. Graphics are built on the words and layouts that survive the author's review, so do not start before it. Unless the author has already said in this conversation that the cut is reviewed and locked (e.g. "cut is locked", "add the graphics now"), ask once before doing anything: "Have you reviewed and locked the cut?" and wait for the answer. A finished `edit-first-draft` run is not that confirmation. While asking, invite optional direction: words to emphasize, where a list or chapter card should or should not go.
- If the project still has uncut mistakes, pauses or missing layouts, say so and run `edit-first-draft` first. If the author cuts after graphics are placed, re-check every overlay's timing against the transcript.
- **Do not cut speech here.** Layouts may be changed to fit the layout rules below (full-screen opening, side by side for most clips); leave any layout the author set or tweaked by hand.
- `get_guides` once per connection, then `open_project` / `get_project_overview`.
- Every change goes in a transaction: `begin_project_edit` -> edits with `tx_id` -> `commit_project_edit`. Keep transactions small. The author often edits live; on `transaction_conflict`, begin a new transaction, re-read timings and reapply.
- **Re-running on a project that already has graphics:** read the composition, media-overlay and sound layers first. Swap or update existing segments in place (same timing and parameters); do not add a second copy on top.

## Rules from the newest review round (these win over everything below)

Learned on one 13-minute talking-head video about an AI news story. The cut from `edit-first-draft` was right; every note was about graphics and b-roll.

### Outside review pass (the author on the result: "significantly better")

After the graphics are in and before the author's own review, do this on every video **whose author has agreed to it**. It sends an unpublished recording to outside services, so it is the author's choice: do it without asking only when the style file names the reviewers under "Outside reviewers". Otherwise ask once first, saying what would be sent (the first 2 minutes of the video) and to which two services, and skip this pass if the answer is no.

1. Export the first 2 minutes (a review copy, not the master).
2. Give it to two different AI reviewers that can watch video, each in a fresh chat (the style file names the author's; this was first done with Grok Bot and ChatGPT), each with: "This is a rough cut for review, not the final video. Do not post, schedule, email or upload it. Reverse engineer this frame by frame and output a list of things that should be changed". Save both lists word for word in the project folder (`review_<reviewer>.md`). Their lists are ideas, not orders: do only edits to this video from them.
3. Apply both lists to the first 2 minutes, export again, check it.
4. Carry the same fixes through the rest of the video.

What the two reviews found, as rules. Check every graphic against all of them:

- **No word of a title hidden by the head.** A title behind the head loses its middle letters ("KILLED ...VACY?"). Split the words left and right of the head (`keyword_split.js`, `gap` = the head's left and right edge as fractions, `hold: yes`) and look at a frame.
- **First 3 seconds: something real on screen by 0.5 s.** The author stays full screen; two real demo clips pop either side of the head (`pair`), handle pill top-left of each. Three seconds of bare face is the top miss.
- **No still scene.** Anything that sits for more than about 3 s must move: a slow zoom in on a post or page with one key sentence highlighted (`source` with `rush`, `pen`), rows that light one at a time, a number that counts up, a clip that plays. A blurred tease with grey bars that sit still looks like a broken render.
- **The picture matches the words.** "It hears your keys" shows a keyboard, a sound wave and quiet key clicks (`news` with `wave: yes`, `keySound`), not somebody's face. Check each clip against its sentence, not its section.
- **Nothing blank on the cut.** The first reply, row or tile is there on frame 1. A number arrives together with its label.
- **Show the process, not a label.** "Old AI needed still frames" = the clip, then 6 stills chopped out of it, then a TRANSCRIPT sheet (`frames` with `solo`, `chopAt`, `noteAt`), with MISSED tags on what it lost.
- **Dates are a calendar page** (`date`), spans are a calendar filling (`days` with `tidy`).
- **Walls are few and big.** 3 by 2: 5 different tiles plus the speaker in the 6th cell (`wall` with `grid: "3x2"`, camera x .669444, y .509259, w .318056, h .468519, `pip: ""`). Never 8 small tiles, never the same clip twice in a wall.
- **No tilted piles.** Posts stand upright and readable, side by side.
- **The speaker window never covers a clip's payoff** (the hands, the screen, the caption). Move the window to another corner or go side by side.
- **No bare talking head over about 4 s.** Punch-in, a pop, or one small sticker beside the head (never on the face).
- **Highlights run left to right, top to bottom**, in reading order, one at a time.
- **Dark clips get lifted** (a brighter copy), and clips with a cut-off watermark or half words at an edge get cropped.
- **Boards and lists build in about 0.8 s**, then hold. Trim long still holds.
- **Framework rows light one at a time with words you can read** (`shield` with `badge`, `badgeAt`, `icon`), never three grey bars.
- **No one-frame flashes at joins.** Look at the frames just before and after every overlay edge and layout change.
- **No silence on a chapter card.** Music carries through it; the riser leads in.

Checks that found these without eyes on every frame (run them on a small 960x540 20 fps export): frame difference of the card area between 45% and 92% of each overlay (near zero = still scene); `blackdetect`; `freezedetect`; mean level of each scene against its neighbours.

Carrying the review through the rest of a video (found on the same video, 2:06 to the end):
- Walls of web pages: `wall` with `grid: "3x2"` and `fit: "page"` (whole page width from its top, so no headline is cut at the sides). A wall title sits on a dark band between the two rows, never over the speaker cell.
- A slow zoom must not cut text at the card edge. On a tight screenshot zoom from small to full (`zoom: "0.92,1"`), not `1,1.1`.
- `news` stops zooming 1.2 s after `freezeAt`. For a held frame that still zooms, set `freezeAt: "99"` and `speed: "0.001"`.
- One-frame flashes come from three places: a source clip with a cut inside the window (scan the source for cuts, then move `start` or lower `speed` so the window ends before it), two full-screen cards that both fade (set `join: "out"` on the first and `join: "in"` on the second, and make the ranges touch), and a camera zoom that starts a few frames after a card ends (start the zoom on the card's last frame).
- A plain talking stretch over 4.5 s with one held zoom gets a second zoom step on a word start (1.08 gradual, then 1.17 instant).
- When the speaker window moves to the bottom left, move the handle chip to the right (`handleAt: "right"`); at the top it lands on the title.

**Plan the visuals before building any (required first step).** Go through the whole transcript, with the script's b-roll column open, and give every stretch one of these, in this order of preference. Write it as a table (time, words said, visual, layout) before making the first graphic:
1. **The real thing.** If the author talks about a post, demo, article or study, play the real clip or show the real page while they narrate, "like a news reporter". Get the clips from the links in the script's b-roll column (`yt-dlp` for public posts; the author's own browser for a picture of a post). Poster's handle on screen, small. Which clips they may show is the author's call, not yours.
2. **A painted fal clip for every metaphor, joke, "imagine...", "it's like...", and abstract idea.** Go looking for these; do not wait to be asked. Aim for 6 to 10 in a 13-minute video, spread out, and list them with the total price in ONE question before spending. A coded animation or plain text on a metaphor is a miss.
   - **A painted fal clip always plays full screen, alone**: no camera card, no corner window, and **no title text on top**. "Let it just show the really cool visual", "let the video clip speak for itself". In the painted scene composition: `pip: ""`, `text: ""`, `highlight: ""`, and `join: "both"` when it sits between side-by-side graphics (without it the camera shows through a 0.2 s fade). The layout under it needs no change; the clip covers the frame.
3. **A framework graphic** for the named method the video teaches (see below).
4. **Keyword text on the talking head** for the rest.

**Opening scene: the author is always full screen.** The first shot (first sentence, about 5 s) is their full-frame face with keyword text split either side of the head. No corner window and nothing over them; but real demo clips pop either side of the head from 0.5 s (`pair`, see the outside review pass above). Side-by-side and full-screen clips start from the second shot.

**Mix the layouts on real footage** (the author: "some of these scenes where there is really cool video footage just let it be full screen, you can remove me or put me in the corner, but we want to vary it up"). Side by side is the base, not the only one. Across the video's clip scenes aim for roughly half side by side, a quarter full screen with no speaker, a quarter full screen with the small corner window, and never the same layout three scenes in a row. Full screen goes to the footage worth looking at by itself: a busy 16:9 demo, a clip with its own labels or captions, a payoff moment. How (news clip composition): `pip: ""` is full screen with no speaker and needs no layout change (the clip covers the frame); `pip: "br"` / `"bl"` needs the layout under it split to that clip and set to the 0.235 corner rect. Only true 16:9 footage fills the frame; stills, pages, square and portrait clips stay side by side. Check a frame of every one:
- The corner window must not cover what is being read. Demo clips often put the result bottom right ("Found on guess 1", "Our deepest condolences"): move the window to the other corner, or drop the window.
- The title moves onto the top of the clip. Keep it when the top is plain footage; remove it when the clip has its own header there.
- The handle chip moves too: `handleAt: "top"` when the window is bottom left.
On that 13-minute video this gave 11 full-screen clips, 12 corner windows and the rest side by side.

**Base layout: side by side.** For most of the video, a clip or page (not a painted fal clip, see above) sits in a big card on the left and the author in a tall portrait card on the right, on the calm violet backdrop (soft violet glow with a few faint stars, `sky()` in `lib.js`; never flat navy, never painted scenery). Fractions of the frame: left card x 0.005, y 0.108, w 0.7065, h 0.785; speaker card x 0.7185, y 0.108, w 0.2745, h 0.785. Rounded corners, small gap, soft shadow, no neon border, no header bar. The camera gets a custom layout with the same rectangle and `border_radius_ratio` 0 (the graphic's hole rounds the corners).
- **The tiny corner window is the exception, for variety** (about 1 shot in 5). Never several in a row. A full clip with a tiny window is still liked for a big single moment (one big demo shot in the hook).
- Full-screen talking head between them, so no layout runs for minutes.

**Two words either side of the face must be symmetrical.** Same letter size, same width column, same distance from the face on both sides. Measure from the middle of the face, not the middle of the frame. Pick words of similar length (SPYING? | PANIC?, not SPY | PANIC?); change the word before stretching it.

**The framework the video teaches gets its own named graphic.** When the script introduces a method ("3-step privacy shield"), that is THE thing viewers should remember and follow. Give it one picture (a painted fal still works well: shield with three panels) and show it at: the promise in the intro, the reveal, the start of each step with that step lit, and the recap with all steps done. Same picture and same short labels every time. Never just text saying "3 STEPS".

**Low-quality clips get sharpened before they are placed.** Compare each clip's pixel size with the size it is shown at; anything stretched more than about 1.3x, or visibly soft, goes through an upscaler. Best is `topaz/upscale/video/precision` on fal (faithful; never the generative or creative ones on real people). Trim to the seconds used first, get an estimate, ask once with a cap. The Mac's built-in upscaler is free and only helps a little. Always start from the original download, not a smaller converted copy.

**Music, risers and sound effects are their own step now: the `sound-design` skill**, run after the cut is locked and before this skill. It wins over the sound notes in this file. This skill only adds the sounds that belong to a graphic (`enter_sound`) and re-checks sound placement after any change in length.

**Music: a different Epidemic Sound track for every section**, chosen for that section's mood, no vocals, about 18 dB under the voice and heard from second 0 (see "Sound mix" below; 12 to 14 dB was called too loud, 20 dB or more got "why is there no background music anymore?"). New tracks for each video, not the last video's.

**Risers lead INTO the next section.** The riser plays under the last 2 to 4 seconds of the old section and peaks exactly on the first frame of the new one, where an impact or whoosh lands. A riser that starts on the chapter card is wrong. One at every section change.

**Show, do not tell (the author's most repeated note).** Before placing words, ask "what picture says this?" and use the picture. Words alone are for the few big emphasis lines. Pairs that worked:
- "second lock" = two padlocks; "photo album" = an album flipping pages; "six days" = a calendar filling up; "failing to stop" = logos running past a STOP sign, not a bar chart; "more stubborn" = the product's logo with a stubborn face; "type into a chat box" = a prompt being typed into a ChatGPT box beside the author; "4 million followers" = a chart with a rocket climbing it.
- If the author names a reel, post or article, show that exact one.
- A number must show what it means. A true chart that does not make the point is a miss.
- A joke or a claim falling apart gets a meme (mushroom character), not a text card.

**Tease lines get a blurred peek.** "I'll show you his results in a moment", "coming up": show the real result heavily blurred with a small COMING UP pill, then show it sharp at the reveal.

**Variety.** The same clip or the same article shot at most about twice in a video. Before building, collect more per source: comments, replies, other articles, the videos linked inside an article, several different paragraphs of it.

**Everything wears the psychedelic theme, and text sits on calm.** Three looks were compared: painted art behind text was "way too distracting", flat navy was "clean but not psychedelic". Right answer: calm violet backdrop, neon theme lettering, art only in the picture itself. On full-screen cards a faint hint of space (about 25%) is fine.
- Never reuse a composition from an older video without restyling it (flat navy panels and Impact lettering came in that way).
- No coloured outlines or glowing borders round cards: "doesn't look premium". Soft shadow only.
- No loose mushrooms floating in the corners of any card. They look pasted on.
- Screenshots: the card hugs the page. No white bars, no dimmed strips above and below, no words cut off at the sides. Keep page zoom at about 1.05; more than that pushes words off the card.

**Chapter cards are the ContentSkills forest card** (moon and mushroom forest painted into the background), title in the dead centre, small "TEST 1" line above it. Nothing else on it. Put one wherever the author says "let's find out" or starts a new test: short pause, full-screen card, then the next line.

**Lists.** An icon on every row. Every row the same number of words and the same letter size; if one row is longer, change its words ("for everyone" becomes "everyone"). Two-choice lines ("danger or hype?") go in a side tray.

**Big emphasis words** ("THAT'S THE MISTAKE") go behind and above the head: one centred line, even spacing, theme lettering (`keyword.js`, `top-behind`).

**The big dramatic beat** ("we're totally cooked"): words behind the head, music stops, about 3 seconds of pause, one boom, a full-screen meme, then the next scene. Once per video. To open a pause: `untrim_segments` with `right_ms` and ripple on, then split off and delete the added microphone piece with ripple off.

**Sound mix.**
- Music sits about 18 dB under the voice, quiet but clearly heard on a phone speaker, with no climb inside a section ("getting louder and louder" at 3:30 was a defect). Tracks jump in level by themselves (one jumped 12 dB at 11:40), so one volume number is not enough: build the beds with `sound-design/scripts/sound_v3.py` and check them with `sound_measure.py`. (An older script pressed every track to one loudness, and two outside reviews found all the tracks then sounded the same.)
- Music starts at second 0 (a dry opening line was tried and read as "no music"), and must fit the story's question (for a privacy scare: steady, low, suspenseful; no upbeat beat, no lead melody).
- Leave a gap of 0.2 s or more before each chapter; drop the music out completely for the big beat.
- Few sound effects. Ordinary cuts are silent. `enter_sound` levels: whoosh and pop -16, impact -12, click -12, riser and success -14. Anything at -6 to -10 sticks out.
- Moving or opening up the timeline does not move music or sound effects. Place them last, and re-check them after any change in length.
- Measure an audio export: voice level against the quietest gaps in each section should differ by about 18 dB, and no chapter card may fall silent.

**Quality check before the author sees it.** Look at one frame per graphic and tick each: centred? rows equal length? words cut off at any side? icon on each row? loose art? backdrop calm? same clip seen already? Then look at the first 10 seconds and every chapter card again at the end.

**Where the code for these pieces is.** Four compositions ship with the theme (`keyword`, `list`, `chapter`, `wipe` in `<theme>/borumi/`, each built from the parts in `<theme>/borumi/src/`), plus the subscribe button in this skill folder. Every other piece named in `code` in these rules comes from the author's own graphics kit, which is **not in the repository**: `keyword_split`, `pair`, `date`, `news` (`wave`, `keySound`), `frames` (`solo`, `chopAt`, `noteAt`, `missed`), `wall` (`grid`), `shield` (`badge`, `badgeAt`, `icon`), `replies`, `days` (`tidy`, `gap`), `source` (`rush`, `pen`), `icons`, the count-up chart, the painted scene and the news clip. The style file says where the author's kit lives; copy it into the new video's folder. With no kit, build the piece the scene needs as a Borumi composition on top of the theme's lettering kit (`<theme>/borumi/src/kit.js`), and read the names above as the description of what each must do. Borumi takes at most 16 composition drafts per transaction. To restyle a placed graphic, create the new composition and swap `composition.media_id` on the segment.

**Painted scene recipe that worked first time (7 of 7 stills kept):** `google/nano-banana-3`, 16:9, 2K, png, about $0.08 each. Prompt: "Ultra-detailed fine-line engraving illustration, thousands of hair-thin glowing contour lines on a near-black deep indigo background, psychedelic fever-dream, UV blacklight poster colours. Subject: <one clear, funny, instantly readable scene with one main character or object>. Composition: <subject> large and centred, the top 18 percent of the frame is empty dark background. Colour palette strictly: electric cyan, hot magenta pink, vivid violet, electric blue, with highlighter yellow-green only for <the one thing to look at>. Fictional person. No text, no letters, no numbers, no logos, no watermark, no jellyfish." Painted clips play full screen with no speaker and no title, so fill the frame: subject centred and large, nothing kept dark for a speaker or a title (drop "the top 18 percent of the frame is empty" from the prompt). Then `minimax/h3-max/image-to-video` at 768P for only as many seconds as the shot needs ($0.08 a second), prompt starting "Animated line-art illustration, static locked camera." and ending "Keep the exact drawing style, colours and composition; no new objects, no text, no camera movement." Look at every still before paying for motion.

## Standing rules from earlier review rounds - these win over anything below them

If the author keeps a written style spec, their style file says where it is: read it before the first graphic. The short version:

- **Review loop.** Check every change on still frames (`inspect_timeline`). Do not export after each change. A short measuring export only when the author asks for one; a full export only when they say final. Before they review, send one contact sheet with one frame per graphic for the whole video, so their notes come in one batch.
- **PiP on screenshare.** Camera bottom-left, about 17% wide, rounded, soft dark shadow, no border or glow, wherever it blocks nothing named or read. Custom layout sources: `screen_1` full, `camera_1` `{x 0.018, y 0.66, w 0.169, h 0.3, border_radius 0.12, shadow {blur_ratio 0.035, a 150, y_offset 0.014}}`.
- **No PiP on a squished visual.** Before/after and comparison panels run full screen (`pip: ""`). If any fullscreen visual looks squished around the PiP, remove the PiP.
- **Two key concepts on a talking head:** WORD (speaker) WORD on one line behind them, in place of a lower banner.
- **Metaphors are painted fal clips,** always full screen with no speaker (rule at the top). Still: `google/nano-banana-3` (16:9, 2K, subject in the left half, right 45% and top 15% dark, thin neon lines, bright cyan and pink mushrooms, people stay people, no text). Clip: `minimax/h3-max/image-to-video` (8 s, 768P, `prompt_expansion_mode: "disabled"`). Convert with `ffmpeg -an -vf scale=1920:1080:flags=lanczos,fps=30 -c:v libx264 -crf 16 -pix_fmt yuv420p`, import, and play it in the painted scene composition of the author's kit (`media_parameters` `clip`; params `text`, `highlight`, `align`, `shift`, `move`, `wait`, `drop`, `join`). Every painted scene gets a slow move and no text on top (an earlier "one-line text at the top" rule was reversed). About $0.72 a scene; ask before any fal spend the author did not request. Replace a coded animation only when the author picks it.
- **Side trays (phone card, side list) sit behind the speaker** (`behind_subject: {quality: "high"}`) so the sweater does not fade into the tray. Check a frame: if the speaker would cover the tray's label, move the camera about 10% left for that scene (custom layout, `x_ratio: -0.1`). Never on a fullscreen graphic. Alternate list sides across the video.
- **Composition `parameters` merge on update.** A key you leave out keeps its old value: set `shift: "0"`, `align: "center"`, `pip: ""` explicitly to reset. `behind_subject: null` turns the cut-out off.
- One primary animation per scene, no box around a coded animation, no corner counters, no badge on tip cards, no abrupt exits, never darken the room, mushrooms not jellyfish, one neon colour per graphic, text one line at the top with no colon.
- **Music** is Epidemic Sound only, a track per chapter, about 18 dB under the voice (the `sound-design` skill).
- **Final audio.** Use `scripts/master_audio.sh voice.wav mix.wav raw.mp4 final.mp4` in place of step 3 under "Loudness, export and upload": it treats the voice on its own stem (noise reduction, EQ, de-ess, light compression), remixes with the music and effects, and lands on -14 LUFS with true peak under -1 dBTP. The header of the script says how to get the voice stem out of Borumi (duplicate the project, delete music and sound effects in the copy, export audio). Ask before deleting the scratch copy.

## Theme: psychedelic blacklight

This skill is written around the psychedelic blacklight theme, the only base theme that ships Borumi compositions so far. `<theme>/` = `<repo>/library/themes/psychedelic/`, with Borumi compositions in `<theme>/borumi/`, images in `<theme>/art/` and the full spec in `<theme>/STYLE.md`. Read the spec before the first graphic of a session. **If that folder is missing, stop and tell the author** (the repository is not checked out, or the theme was moved); do not substitute another theme or draw a look yourself. Do not restyle it, and do not use compositions from another look unless the author asks for them on that video.

**Core idea: AI paints the art; code only animates it and draws the letters.** Never draw scenery (mushrooms, planets, skies) with code, and never replace the painted images with gradients or shapes.

| Graphic | Composition | Images to set (`media_parameters`; files in `<theme>/art/`) |
|---|---|---|
| Keyword text | `<theme>/borumi/keyword.js` | `background` = `16x9/bg-space.jpg`, `mushroomA` = `cutouts/mushroom-pink.png`, `mushroomB` = `cutouts/mushroom-cyan.png`, `sparkle` = `cutouts/sparkle.png` |
| Bullet list | `<theme>/borumi/list.js` | `background` = `16x9/bg-space.jpg`, `mushroomA` = `cutouts/mushroom-pink.png`, `sparkle` |
| Chapter card | `<theme>/borumi/chapter.js` | `background` = `16x9/bg-forest.jpg`, `mushroomsLeft` = `cutouts/mushrooms-a.png`, `mushroomsRight` = `cutouts/mushrooms-b.png`, `mushroomA`, `mushroomB`, `sparkle` |
| Intro wipe | `<theme>/borumi/wipe.js` | same as chapter card |
| Subscribe button | `compositions/subscribe-button.js` (this skill folder) | `mushroom` = `cutouts/mushroom-pink.png`, `mushroomB` = `cutouts/mushroom-cyan.png` (they pop out from behind the button on the click; the button itself stays the red YouTube button) |

Setup, once per project: `import_media` the 7 images (2 in `<theme>/art/16x9/`, 5 in `<theme>/art/cutouts/`), then `composition_source` open + `create_composition` for the 4 files in `<theme>/borumi/`. The art is stored with Git LFS: if an image is a few hundred bytes of text instead of a picture, run `git lfs pull` in the repository first. Videos here are 16:9; `<theme>/art/9x16/` is for vertical videos and the compositions do not use it yet. Reuse those media IDs on every segment. A segment with an empty image slot renders a dark fallback, which is wrong: every psychedelic segment must have all its images set.

Style rules that must hold in every frame:
- **Lettering:** Poppins Bold, dark navy letter bodies (never a rainbow or coloured fill), thin neon cyan rim, a second thin line just inside it, soft magenta glow that pulses. This is built into the compositions; do not override `rim` or `accent` colours.
- **Highlighter yellow on exactly 1 word or phrase per text**, the most emphasized one (FREE in "IT'S ALL FREE", 30 MILLION in "30 MILLION VIEWS"). Always set `highlight`; a short keyword may be highlighted whole (RECAP, OPEN SOURCE). Never two separate highlights.
- **Hot pink and hot coral are tiny accents** (under 2% of the frame). Already in the compositions; do not add more.
- **Canvas** stays as `edit-first-draft` set it (Landscape 16:9, navy wallpaper with the pink wave). It suits the theme; do not change it.
- **Room dim behind the speaker on head-level keyword text and giant numbers** (built into `keyword.js`; turn on behind-subject so only the room darkens, never the author). Elsewhere, do not dim the room or add a scrim.
- Motion is subtle and slow (built in). Leave `entrance_transition` / `exit_transition` as `instant` on keyword, list and wipe segments; chapter cards use `auto`.

## Placement rules (all graphics)

- Nothing on screen may ever cover the author's mouth or lower face.
- Time every graphic to the word it belongs to, read from the transcript (`get_transcript`, or `export_transcript` as SRT for searching).
- Check each new graphic on a real frame (`inspect_timeline`) before committing.

## Graphics

- **Intro wipe**, where the intro opens on the title words: `<theme>/borumi/wipe.js`, about 2s, as two segments over the same range: layer `back` (default) with `behind_subject` quality `high`, carrying the `left` / `right` words (they land either side of the author's head, never over it; the right word is the highlighter one), and layer `line` on a second overlay track with `left` and `right` empty and behind-subject off.
- **Outcome previews in the intro.** Screenshare tutorials show the finished result in the intro: short, sharp clips of the outcome (not the whole thing), as rounded media overlays on top of the fullscreen talking head, each appearing as it is mentioned. Keep these sharp. The one exception is a tease line ("I'll show you the results in a moment"): that gets the blurred peek from the rules at the top. Media overlays have no volume control, so import a muted copy of any clip that has sound (`ffmpeg -i in.mp4 -an -c:v copy out.mp4`).
- **Keyword text** on fullscreen talking head (`<theme>/borumi/keyword.js`, 2 to 4s, 1 to 3 words, upper case):
  - About **80%** of keywords: `layout` left at `top-behind`, `behind_subject: {quality: "balanced"}`. One straight line behind the author's head; hair covering the middle letters is the intended look.
  - About **20%**: `layout: "side"`, `side` = the emptier side of the frame, behind-subject off. Text stacks beside the head. Use it on the segments where the head sits highest in the frame (least room on top). Check on a frame that the column is clear of face and hair.
  - Text never goes below the chin.
- **Spoken lists** on fullscreen talking head (recap, "three things...", feature rundown): `<theme>/borumi/list.js`, `behind_subject` balanced, `items` one per line (short, upper case, up to 6 so each gets its own badge colour), `times` = seconds from segment start when each item is said. The newest item turns highlighter yellow by itself. Keep items short enough to end before the author's hair; check the frame with the last item showing.
- **Split-screen list (approved layout, use for variety).** Camera fills the left half (custom layout: x 0, y 0, w 0.5, h 1, radius 0), list rows fill the right half (`list.js` with `split: yes`, `mode: rows`, short one-line items, optional `mark: check` or `cross`). Easier to read than text beside the head. Background on the right is calm and glowing (blurred art, neon haze, plain dark rows), never the busy forest painting. Alternate it with the side list (speaker full frame, numbered list on the space sky at the LEFT, `mode: side`, `side: left`, because eyes read left to right), which is also approved; do not use the same list layout twice in a row, and never drop an approved layout entirely because it was overused.
- **Keep the author visible on any graphic longer than 4 seconds.** Default is the side-by-side layout (rules at the top). For the occasional corner window: the graphic stays full size, set its `pip` parameter to the corner it leaves free (`br`, `bl`, `tr`, `tl`) and give the layout over the same range a matching custom rect (width and height 0.235; x 0.745 right or 0.02 left; y 0.735 bottom or 0.03 top). Check a frame: the window must not cover text. Under 4 seconds, full screen is fine.
- **Keyword text behind the head is for the few big keywords that need emphasis**, not every phrase. A handful per video.
- **Spoken numbers** ("2 million views", "20 minutes"): plain text beside the speaker, straight on the footage (`layout: plain`, `side` left or right, yellow `accent`), two numbers one each side. No side tray, no article cutout.
- **The first 10 seconds carry the most**: a punch-in or cut on nearly every sentence, each with a sound.
- **Floating tiles around the speaker** (approved layout, reuse it): when the author lists kinds of people or things ("a chef, a doctor, a cowboy..."), the `icons` piece of the author's kit pops up to 8 square picture tiles either side of the head, straight on the footage, each as it is named (`picA`..`picH`, `times` = seconds from segment start). Tiles carry the blacklight frame built into the composition (neon gradient rim, glow, corner star). Nothing over the face; no behind-subject.
- **Card backgrounds** use the calm space sky, the same as the other graphics; never busy painted art behind text.
- **Steps text** (layout 2 only): upper-right, in the column above the camera, fixed position, bold title, numbered steps in the author's exact wording. Normalise mismatched quote marks and say so. Split it so it is hidden whenever the layout is not layout 2.
- **Subscribe button.** Whenever the author says "hit subscribe" or similar ("subscribe", "make sure you're subscribed", "hit that subscribe button"): red SUBSCRIBE button pops in at bottom centre, a cursor clicks it, it turns grey "SUBSCRIBED" with a bell, then leaves. `compositions/subscribe-button.js` (2.6s, click lands 1.0s in; start the overlay about 0.1s before the word "subscribe"; `enter_sound` pop at low volume). Find every occurrence by searching the whole transcript for "subscri": intro, outro and anywhere between. Do not also put "SUBSCRIBE" keyword text there.
- **Chapter cards** at each topic change (often where the author says "so we just covered..."): `<theme>/borumi/chapter.js`, full screen, 3s, starting at the scene boundary, `number` ("01", "02", ...) and `title` (upper case, 1 to 3 words), with a riser sound on entry. Leave `number` empty for an unnumbered card.

## Sound

- **Intro riser (required, every video).** A riser sound in the intro to build suspense, rising under the hook and peaking as the intro hands over to the first section (or on the outcome reveal, if there is one). This matters more than any other sound cue; never skip it. Keep it under the voice, not over it.
- **Chapter risers** into every new section: they end on the cut to the new section, they do not start there (rules at the top). The low-volume pop on the subscribe button.
- **Background music and levels:** see "Sound mix" in the rules at the top, and the `sound-design` skill.

## Borumi's export limits (test before the final export)

A graphic can look right on every still and still stop the export. Borumi's export renderer has two hard limits, and only a real export enforces them: `inspect_composition` and `inspect_timeline` draw the same frame without complaint, even at a 3840x2160 viewport. The app shows only "Export failed". The reason is a "Renderer error" line in Borumi's log (macOS: `~/Library/Application Support/borumi/logs/<session>/<pid>-0.log`), naming the composition and the time on the timeline.

- **One layer** may not pass 8192 px on a side or 32 megapixels ("layer exceeds 8192 pixels per axis or 32 megapixels"). Seen with a picture scaled by hand past the frame inside a blur layer. Draw it into the frame box with `{ fit: "cover" }` instead.
- **One frame** has a 256 megapixel budget for all its layers and effects ("frame exceeds the 256 megapixel layer/effect budget"). Measured, not documented: each `ctx.applyShader` layer costs about two full frames of it, however small what it draws, and clipping the layer does not lower that. Blur layers are cheap. The theme's neon lettering (`blLetters`) makes one shader layer per call, so every glowing word on screen is one. At 3840x2160 a frame with 12 passed and with 13 failed. A 1920x1080 export has four times the room, so the problem never shows there.

While building, for a video that will be exported above 1080p (ask the size, or read it in the style file, before the first graphic):
- **At most 10 shader layers in a frame**, which in this theme means at most 10 neon words on screen at once: title, rows, labels and a side tray's title all count. A scoreboard of four rows with two words a side is 16 plus its title.
- A graphic that needs more words draws its lettering in shared layers: all the words' glows into two blur layers, then one shader layer per colour and size, with each letter carrying its own top-to-bottom body shade (a gradient in one colour channel that the shader reads back). The picture is the same, and the four-row board drops from 20 shader layers to 6.
- Tried, and no help: clipping each word's layers to its box, sharing only the glow layers, turning motion blur off.

Test before telling the author the video is ready to export, and again after any change to a graphic:
1. Tell the author first: a failed test shows as an "Export failed" pop-up in their app.
2. Export the whole video at the final size, 20 fps, quality low (`export_video` with custom settings) into a scratch folder. It takes about two-thirds of the video's length.
3. If it fails, read the log line, fix that graphic, and export again from a few seconds before the failure to the end. Repeat until a run reaches the end.
4. Then export a few seconds at the final frame rate over each of the heaviest moments. 20 fps draws every third frame of a 60 fps export, so a peak that lasts a frame or two can slip through.
5. Delete the test files. In the report say what was tested and what was not: the final export is the first true run from start to end.

## Loudness, export and upload

Only after all edits are committed and the author says editing is finished (an export is stale the moment they change something). Target loudness is always **-14 LUFS**; Borumi has no loudness normalisation, so it is done on the exported file.

1. **Name.** The file is the full Borumi project name plus `.mp4`. Do not shorten it. If the style file gives a naming pattern and the project name does not follow it, or the name carries a suffix like `_test` or `_copy`, ask the author for the right name before exporting.
2. `export_video` at the size, frame rate and quality the style file gives (preset `balanced` when it gives none) and wait for completion. Above 1080p, the test under "Borumi's export limits" must have passed first.
3. Normalise to I=-14 LUFS with true peak near -1.5 dBTP, video stream copied (`-c:v copy`). Raw voice exports sit around -20 LUFS with peaks near -1 dBFS, so two-pass `loudnorm` cannot stay linear, falls back to dynamic mode and lands short (about -14.7). What works: `-af "volume=<G>dB,alimiter=limit=0.71:attack=5:release=80:level=false"`, starting at G of about 8 dB, measuring with `ebur128=peak=true`, and adjusting G until integrated loudness is within 0.2 LU of -14 (about 9.6 dB last time). Keep the un-normalised export locally with a `_raw` suffix; the normalised file carries the final name from step 1.
4. Measure the final file with `ebur128=peak=true`: integrated loudness, true peak, loudness range.
5. **Upload the normalised file where the style file says.** Upload without asking only when the style file names the destination and says the agent may upload there without asking each time; when it names one and does not say so, ask first, naming the file and the destination; with no destination named, say where the file is and stop. First list the destination: if a file with the same name is already there, ask whether to replace it or keep both; never overwrite or delete without a yes. Upload nothing else there (no raw export, no audio).
6. Confirm the upload by listing the destination, and report the link.

## Reporting
- List what was added, by type, with timestamps.
- Give the final file name, the three loudness numbers and, if it was uploaded, the link.
- Say plainly what was not verified. You did not listen to anything and saw only still frames; do not imply the sound mix or motion was checked.
- Name any graphic that could not be placed without covering the face or needing a layout change.
