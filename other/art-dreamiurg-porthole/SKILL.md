---
name: art
description: This skill should be used when making or changing any picture in a Porthole game - "redraw the hat", "the sprite looks wrong", "add an illustration", "make a launcher icon", "regenerate the art", "does it look like pixel art" - whether it is drawn in code, by a tool or by an image generator. A new thing to buy, wear or tap starts with the feature skill, which calls this one.
---

# Make game art

Art here is built by tools, so a picture can be remade and checked. A generated header edited by hand is overwritten by
the next build, without a word.

1. Read `apps/porthole/docs/pixel-art.md` for the shared craft, and the game's brief for its own look. Never borrow
   another game's palette, font or characters.
2. Change the source: the game's art tool, or the original picture under its `art/`.
3. `make -C apps/porthole art`. If it does not cover that picture, run the game's own tool.
4. Look at the result at its real size on the round screen (`tour` skill), not only at the sheet. If a tool printed that
   it skipped a preview because Pillow or Node is missing, say so.
5. `python3 apps/porthole/tools/pixel_audit.py "<Game name>" <shots>` for a pixel-art game, and report what it found.
6. `make -C apps/porthole check` proves the committed output matches its source.

## Compose for the visible picture

Block in the round mask, longest dialogue and controls before placing faces, hands and clues. Compose both
views. The covered frame must carry the action on its own. If the panel can hide, toggle it at native
size. Use a landmark to spot unwanted shifts or zoom. Check the rim for cut-off figures or unfinished scenery.
Check [physical continuity](../game-continuity/SKILL.md#predict-before-moving-on) before making more views.
Trace paths both ways at full width, including through doors. Check where feet and wheels meet the ground.

Watch moving layers cross silhouettes and controls. Do water glints spill onto a coat? After a pan or drag,
compare the edges around fixed buttons with a clean redraw at the same position. Check maps, portraits
and puzzle inserts beside the scene they belong to for changes in pixel scale, light and palette.

For a port or compression change, compare a reference and an actual decoded frame at the same state, crop and
animation phase. Check lettering, faces, gradients and thin edges. Watch a loop and transition at play speed for
seams, drift, distracting motion and loading pauses. Check the least legible frame with effects active. Ask a
fresh player to identify a small clue before feedback. Record deliberate differences and check the
[device budget](../feature/SKILL.md#device-budget).

For browser captures, wait for image decoding and a painted frame after changing visibility or crop. Compare
separate builds and investigate blank or changing frames before shipping the pack.

## Generated pictures

Use an image generator only for a single still picture, or a figure that moves as a whole. Frames drift from one to the
next, so anything with poses is drawn by a tool. Always convert a candidate through the game's own pipeline and judge it
on the real screen; a raw image tells nothing about how it survives a small palette. Offer three or four converted
candidates, and let a person choose. Keep the original and its prompt in the repo.

## Per game

- Pets Club's dog, Biscuit's scenes, Pumpkin's cake and ghost: `references/games.md`.
- Book covers and pictures: the `content` skill.
