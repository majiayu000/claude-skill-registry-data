---
name: trained-eye
description: "The eye of a designer who has studied great creator reels frame by frame. Use it every time a reel is planned, storyboarded or checked in Studio, when the person shares a reference reel, and when someone asks why a reel works, what looks off, or how to make it look as good as a top creator's. Works the same for Claude Code and the Codex agent: it is only MCP tools and files."
---

# The trained eye

A tastemaker does not guess. They have looked at a lot of great work, they know why each choice in it works, and they can say exactly what is off in a draft. Studio's eye is `library/eye/`: one entry per great reel, each built from its real frames (the face measured on every frame, the words timed from the speech, the cuts found by script, the fonts matched to our own by kit/title_fonts.py), with a "why" for each choice that names a principle from the book skills in `video-ai-skills/` (Murch, Bartsch, the type books, Visual Design, Graphic Design Bible, Cashvertising).

## How

1. Plan from the eye. `studio_plan_video` pulls the 2 or 3 closest entries by itself (the person's reference reels first, then the closest by topic and energy) and returns them as `eyeRefs`, saved in the job's `eye-refs.json`. For more, or before a plan exists, call `find_reference_recipes` with `refs` (the reference reel links or library ids) and the topics. Read each card: the font pair, how big the hero letters are against the frame, where titles sit against the head, the palette, where cuts land against the words, how few effects, the easing, the hook in the first 1.5 s and the closing ask.
2. Shape your own plan from those numbers: the hero size, the title zone, at most as many title colors, first words on screen as early as theirs, cuts in the pauses, and as few effects. The person's words, colors and footage stay theirs.
3. Check the board. After every storyboard, call `studio_eye_check`. It compares the drafted board with the same entries and says what is off in plain words, with the time: "The title at 0:03 is 40% smaller than @kalylsfilms's (letters 6% of the frame height, theirs 10%)", "sits in front of the head while @kalylsfilms places it above". Fix each one before you show the board, then check again. The same lines show on the storyboard cards and as warnings in `studio_judge`.

## When

- Every new reel: at the plan, and after every storyboard.
- A reference reel is added: pass its link in `refs` so its entry leads, when the library has it.
- The person asks "why does this work", "what is off", "make it look like them": answer from the entry's `why` lines, with the frame time and the principle's name.

## Where

- Entries: `library/eye/<account>/<shortcode>.json` (the recipe with the same id is in `library/recipes/`).
- The principles a "why" may name: `library/eye/principles.json`.
- The comparison of a job: `jobs/<job>/build/storyboard/eye.json`.

## Avoid

- Copying a creator's words, logo, face or footage. The eye teaches sizes, places, timing and restraint.
- Fixing a difference the person asked for (they want small captions, a title over the face): their ask wins; say so once.
- Taking a color the person ruled out because a reference has it (lime in the seed reel): their no wins.
- Making captions smaller to match a reference. Bigger captions are never flagged: legibility first.
- Inventing a measurement. Unknown stays unknown; say "the library has no entry for that reel" when it has none.
- Naming tools, files or principles' ids to the person. Say what they see: "the title is a lot smaller than in their reel and sits on your face".

## Examples

- Plan: the eye card for @kalylsfilms says gold heavy condensed caps about 10% of the frame height in a band above the head, one red brush word laid on the gold, captions small at the bottom, cuts only in pauses, the first word on screen at 0.25 s. Your plan: the hook word on screen in the first quarter second, big and above the head, one brush accent on the key word, nothing else on screen.
- Check: `studio_eye_check` says "The titles use 5 colors compared with a maximum of 2 for @kalylsfilms." Pick the gold and the red, make the rest white or gold, and draft again.
