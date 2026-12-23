---
name: reelsmith-broll
description: Add the user's own pictures or clips as B-roll over the speaker in a Reelsmith reel. Use when the user hands over images or clips to show, or asks for cutaways.
---

# reelsmith-broll

Part of the `reelsmith` skill (step 7, plan and render). B-roll is only what the user gave you:
never fetch pictures from links or invent them.

1. Ask which pictures or clips the user has, and what each one is for.
2. Pick the layout, spacing and transition from the style's planning guide (its B-roll section
   lists the layouts and the limits); `list_assets` names the transitions.
   For two to four pictures or clips at once (a set of products, a before-and-after of a few
   shots), use `collage`: `path` plus 1-3 `extraPaths`, shown as a grid above the captions on
   black, one tile appearing at a time. `holdMs` (600-5000) moves an outline from tile to tile.
   Pictures and video clips mix freely. A clip tile is muted, plays from the item's `trimStartMs`
   (one trim for every clip tile) the moment its tile appears, is cropped to its tile around
   `focus`, and holds its last frame if it ends before the collage does (`BROLL_CLIP_SHORT`
   names the tile). Pick clips whose action sits in the middle of the frame: a tile is small.
   Up to four clips decode at once, so keep a collage of clips to a few seconds.
3. Anchor each B-roll to the words it proves, after the speaker's first sentence and never over
   the hook card.
4. After `render`, `look` at the middle frame of every B-roll, fix with `revise`, render again.
