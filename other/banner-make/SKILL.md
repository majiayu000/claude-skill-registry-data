---
name: banner-make
description: Make a new faction banner for Argonia - decide from the records that an owner needs one and take its mark from the lore, generate the mark's stencil with Fal, dye it into a held Incaendo banner cloth with the emblem tool, build its texture and its named static, add its palette row with what it was made for and the name the crosshair shows, look at it beside the game's own banner and the other faction banners, and hand it to the places that hang it. Use when a faction, order, company or state the records give a hall, a seat or a place has no banner of its own; never to restyle one of the approved banners without the owner's word.
---

# Making a faction banner

A faction banner is a held Incaendo banner cloth with the faction's mark dyed (or, for a secret faction, scratched)
into it, the way Skyrim dyes a hold's banner. The mark is a stencil we generate with Fal; the dyeing, the texture and
the record are made by our tools from the player's own copy of the cloth. The banners made this way so far are the
rows of `newworld/sources/art/faction-banners.json`; each new one is a row there and follows every step below.

## 1. Is a banner warranted

- A banner is made for an owner the records give ground to: a faction, order, company or state with a hall, a seat,
  a post, a ship or a place it runs (the place record's holder, its `influences`, a design table's row, a story
  line's seat). A banner hangs only on what its owner runs (`place-signs`, Banners and signs), so an owner with no
  ground in the records gets none.
- No town or place has a banner of its own; a state's banner is a faction's banner. A secret body (the Toh-Reel-Ka,
  the Shadowscales) has no banner; a hidden one (the Eelskins, the Chainbreakers) has a scratched mark, shown only in
  its hidden rooms.
- Never redo, recolour or restyle an approved banner; a change to one is made only on the owner's word.

## 2. The mark, from the lore

The lead (or the agent briefed by the lead) decides the mark before any picture is made: whose hand made it, in what
world, and what one thing the owner would put on cloth. Read the owner's section of the lore whole
(`story/lore/extrapolation/`, `story/design/quests/lines/<line>.md`) and take the mark from what the lore says of
the owner (its name's meaning, its founding, what it guards or trades), citing the lines in the row's `line`. One
concrete picture, few parts, readable from 30 m: "a cog on three waves in a ring", "a planted nut split open, one
shoot rising". Write it as the row's `look`.

Choose it distinct from every other banner of the set, in mark and in colour: compare it with the `look` and cloth
of each row, and measure the candidate cloths (their median colour over the cloth the model shows) before choosing.
The cloths are Incaendo's banners 41 to 47 (red, brown, purple, blue, teal, ochre, green); a colour none of them
has is reached by `recolour` (below) from another held Incaendo cloth's colour.

## 3. The stencil, by Fal

- Model `fal-ai/nano-banana-2`, text to image, `aspect_ratio` "1:1", `output_format` "png", 4 candidates at a time
  ($0.08 an image at list price; report the cost).
- The prompt, in this shape: "A single heraldic emblem for <who, in a clause from the lore>: <the concrete picture>;
  <its composition: tall, reading top to bottom, as the mark hangs down the banner>. Flat solid black ink silhouette
  on a plain white background, centered, bold simple shapes readable at a small size, slightly irregular hand-cut
  stencil edges, no text, no letters, no border, no shading, no gradient, no texture." A scratched mark instead: "Flat
  graphic on a plain pure white background: a crude secret mark of <picture>, drawn as a few rough uneven black
  scratch strokes, as if cut quickly with a knife point, with gaps where the blade skipped. Only black lines on flat
  white."
- A mark is never drawn by a stroke script or described to the owner in words alone: it is a generated picture,
  looked at.
- The job is written into `tools/newart/pending_fal.json` (endpoint, `submission_key` so a resend never pays twice,
  input, cost, `save_to` under `out/newart/faction-emblems/<id>/candidates/`, `then`) and sent by a session with the
  fal tools, or with `FAL_KEY` set by the music recipe's queue call (`tools/newworld/fal_pending.py`, `run`). The
  entry is deleted once its outputs are saved and the row made.
- Pick one by eye against the brief and beside the other stencils (the bucket below). Fix a small fault by hand on
  the pixels (erase a stray part, turn the mark to hang down the cloth with `rotate(90, expand=True)`), never by
  another round of prompting for a detail. A failed set is prompted again from the brief, at most twice; then the
  brief is rethought.
- Store the stencil as `<id>.png` in the stencil bucket named by the file's `stencils`
  (`aws s3 cp <file> s3://argonia-private-050977237313/nw/art/emblem-stencils/<id>.png`); a later version is
  `<id>.v2.png`, the earlier kept. Stencils are our own art, kept only in the private bucket, never committed.

## 4. The row

Add one row to `newworld/sources/art/faction-banners.json`, after the last, with every field the others carry:

- `id`, `edid` (`ArgoniaBanner<Faction>`), `stencil`, `model`/`texture`/`texture_key` (the Incaendo cloth),
  `how` (`dye`; `scratch` for a hidden mark, with `depth`), `colour` (the mark's dye), `fit: "cloth"`.
- The dye's numbers, as the set has them: `enlarge` 2, `field_sat` 0.3, `ratio` 2.9 (the mark that many times the
  field's brightness; under 1 for a dark mark on pale cloth), `tint` 0.4, `breakup` 0.6, `fade` 0.3, `mute` 0;
  `thicken` for thin strokes; `recolour` {texture, model, texture_key of another held cloth} to take its colour;
  `wear` for a mark worn by hand.
- A mod's banner given our mark (a banner carried from a mod is in general replaced by our own version): the row's
  `model`, `texture`, `texture_key` and `normal` are the held banner's own, its `bounds` copied from the catalogue
  (`tools.places.draft.io.catalogue_bases`), and `clear` ({box, k}) takes the mod's own mark out of the cloth before
  ours goes on (box: the fractions of the cloth's bounding box the old mark sits in, clear of the cloth's border;
  look at the cleared cloth before the mark goes on). The mesh stays the mod's, read from the player's install; only
  our texture is new. Its model joins ArgoniaSignNames' list (`skse/ArgoniaSignNames/core/signnames.h`) so its name
  shows alone. One owner may have a row per cloth it hangs on: the Xeech-Leel's pole banner and its Xanmeer cloth.
- A ruling power's banner (a state, the party in power) may carry a gold-thread trim, never on the mark: `trim`
  {colour (a muted gold, about [220, 175, 85]), ratio (about 3 times the field), and either `held: true` (the held
  cloth's own embroidered trim, such as the Xanmeer banner's zigzag, re-threaded in gold) or `zigzag` {stroke,
  width, inset, period} (a zigzag between two lines down both long sides of a plain cloth)}. The tool works it in as
  stitching, skipping the weave's raised threads; keep it only if it reads as embroidery at walking distance and not
  as a flat line.
- `key` and `txst`: the next free pair of ArgoniaOwn.esp (keys from `00D010`, texture sets from `00D000`, in row
  order); check no other record uses them (`grep -rn` over `newworld/` and `tools/`).
- `name`, `faction`, `shown` (`open`, or `secret` for a hidden mark), `shown_name` ("Banner of <the faction>", what
  the crosshair shows), `made_for` (the owner) and `owner` ({"faction", "words"}: the words the owners check finds in
  the records of what it runs), `line`, `look`, `where` (what the owner runs, by place and building, as the records
  have it) and `replaces`.

## 5. Build and check

- `python -m tools.newart.banners build --only <id>`: the texture, an uncompressed BGRA DDS with its mips under
  `~/.argonia/derived/argonia-banners/textures/argonia/banners/<id>.dds`, made from the player's copy of the cloth
  (decision 0014: never committed; `places_deploy.sh` builds and sends it).
- `python -m tools.newart.banners check`: present, a DDS with its full mip chain, the mark standing out of the cloth
  round it (its strokes at least 1.5 times further from the cloth's own level than that cloth varies, read in the
  mark's own surround, so a trim or the next piece of an atlas sheet is not taken for cloth). `make land` runs it for
  any change to the banner records or the banner tools; run it before the banner lands, and where the mark is faint,
  dye it deeper on the same cloth (step 4's `colour` and `fade`), never redraw it.
- The record of ours follows from the row: `tools/places/own_bases.py` makes it a named activator over the held
  model with its cloth swapped, named by `shown_name`, in the piece index with what it was made for
  (`python -m tools.places search query "faction banner"`). `pytest tools/tests/test_faction_banners.py
  tools/tests/test_sign_names.py` proves the record, its name and that the crosshair shows it alone.

## 6. Look

- `python -m tools.newart.banners render --out out/newart/faction-emblems/<id>`: the banner on its model face on and
  from a standing eye at 2, 8 and 30 m beside the game's red banner, and the cloths of the whole set side by side
  (`fit-sheet.png`). Read it cold: does the mark read at 30 m, does it look dyed into the cloth and not printed on it,
  is it distinct from every other banner of the set?
- A banner made over a mod's cloth is judged whole, at full size, beside the mod's original, in a loop:
  `python -m tools.newart.flatview <mesh> <out.png> <held texture> <our texture>` lays both on the mesh face on at
  the same size and light. Write what falls short of the original (weave, wear, depth of the dye, how the mark and
  the trim sit in the cloth, the edges, the mark's scale against the original's, resolution), change the row, render
  again, and keep each round's pair under `out/newart/faction-emblems/<id>/` (never committed), until the two read as
  one hand. What made the Xanmeer cloth match: `rehue` (the held cloth dyed another colour, its own lightness, weave
  and pale trim kept) in place of `recolour`; no `enlarge` (the original's resolution); `clear` with `k` low enough to
  leave no ghost of the old mark; `fit_size` taking the old mark's height; the mark worn with fine, small `wear`
  (patches and breaks, no bleed or warp) and a high `breakup`, so it prints into the weave as the original's did; the
  trim re-threaded with `tinted`. On the last round a `reader` with no brief is shown the pair, ours on the left, and
  asked which is the original; it passes when the reader cannot tell or picks ours.
- In the studio, hang it where it belongs in one place and look at it there (`look <place> at <ref>`).
- The owner judges the look: post the still and the fit sheet for his word (the lead posts). Until he approves, the
  banner hangs only in the place that needed it.

## 7. Hang it

Hand the key to the places whose records give the owner ground; each place's agent hangs or swaps it there by
`place-dressing` (`signhang`, `look <place> swap <piece> <key>`), and `python -m tools.places owners <place>` shows it
tied. A banner that replaces a carried one goes in by `swap`, like for like, at the carried banner's own position,
turn and scale. Record the cost (images times $0.08) in the hand-back.
