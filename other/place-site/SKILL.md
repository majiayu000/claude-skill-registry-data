---
name: place-site
description: Put a place's source onto our ground - decide how much of the source's ground to bring, choose the one transform and height from sections, lay the baseline (every source piece in the footprint, the carried ground, rooms, walks and the source's walking mesh) with draft wholesale, then fit it to our ground by hand (mounds with the land brush, units sunk or moved whole, steep banks dressed with rock) and clear the world's plants. Use for a place's baseline, when a structure sits badly on our ground, and when a post or leg stops short of it.
---

# Ground, baseline and fit

Step 3 of the place path ([place-system](../place-system/SKILL.md)). Before: the source pinned (`place-plan`).
After: the settlement's design (`place-design`), then the adaptation (`place-adapt`).

## The first draft, in order

1. `python3 -m tools.places draft <place_id>` once, on a place with no draft: the frame (people rows, quest spots,
   `place.json` `fit`); its exterior pieces are replaced in step 3.
2. The transform in `fit` (section 1) and the ground (section 2).
3. `draft wholesale` (section 3): the pieces, then `--rooms`, then `--walks`. The plain run re-lays every exterior
   piece and clears paths, land rows and agent edits, so it is refused on a place holding hand edits (re-carry with
   `--rooms` or `--walks`, or change by hand or by a stage; `--discard-hand-edits` only to lose them deliberately).
4. Commit, then hand work: fit to our ground (section 4), the adaptation (`place-adapt`), rooms (`place-rooms`),
   people on the furniture (`place-npcs`), quest spots (`place-story`).
5. The rule stages on the place as it stands: `draft sap`, `draft stations`, `draft hang` where a Hist's trees lack
   lanterns, `draft primitives`, `draft clearance`, `draft names`, `draft jail` (`place-dressing`, `place-law`),
   each looked at.
6. Verify once (`place-check`).

## 1. The frame the baseline is laid over

The site's notes are read (`python -m tools.places site <place_id>`, `place-plan`), the source bundle exists
(`python3 -m tools.places source <place_id>`) and the ground bundle stands on the deployed world
(`extract --ground <place_id>`, `ground-check <place_id>` passes; the world is settled first, skill `world-build`).

Set the transform in `place.json` `fit`: `pivot` the source point that becomes the place's middle, `anchor` the point
of ours it lands on (the record's position unless the record's siting needs another point inside it), `rot_deg` the
turn. Choose the turn so the source faces our water and banks as it faced its own, and so our ground fits the
source's best: compare sections of our ground and the source's (`look --source <id> section`, `look <place>
section`) across two or three axes at each turn worth trying: set `rot_deg`, run `draft wholesale <place_id> --offset
<u> --dry` (it reads `fit`) and section the carried relief against ours.

## 2. How much of the source's ground to bring

The world's ground is a fixed base, never regenerated (skill `world-build`): everything this skill does to the
ground (the carried ground, a mound with the land brush, a pad, a bank) is the place's own patch, in its
`land.jsonl` and `paint.jsonl`, laid by its build over the cells the place covers. Never ask for the world's
ground to change to fit a place.

The source's builders shaped their ground and built on it, so their place fits the ground it stood on. Decide by
sections, per part of the place:

- **All of it**: the source's whole relief inside the footprint (a town on its own mound, a marsh onto a marsh).
- **Only a structure's own platform or a district's own terrace**: `--carry-radius <u>` round the middle, and
  `--cap <u>` on the change (a district's terrace capped at about 300 units and eased to our level, never a whole
  hill brought into a flat site).
- **None**: a flat source onto flat ground (`--cap 0`). A pond's bed brought as mud: `--keep-wet`.

Our water line never moves and the source's water is never brought (its bed may come as mud with `--keep-wet`);
nothing outside the footprint changes. A steep bank inside the place is allowed where it is dressed with rock and
cliff pieces (Tropical Skyrim's among them); bare stretched ground is a fault.

## 3. Lay the baseline

1. Choose the one height offset (z, in game units, added to every source height) from sections: the source's walked levels over our ground where the place is
   entered, its posts' feet in our ground, not on it. A source whose districts sat at different heights on a hill
   takes one offset per district body instead: name them in `fit.districts` `[{name, clusters: [source cluster
   ids], offset: <u> | "auto"}]` (`"auto"`: our ground less the source's under the district's buildings), each a
   group of house clusters whose own grounds lie within the cap of one another; position and turn stay the one
   transform. Each district is laid rigidly at its offset with its own terrace under it (capped by `--cap`, about
   280, eased to ours); every other source cluster moves whole with the carried ground, a loose piece by its own.
   The resolved offsets are written to `wholesale.districts`, which the carried walking mesh, the rooms' arrivals and
   the walks read. Bridges and stairs between two districts are the joins to mend by hand (`units --joints`).
2. `python -m tools.places draft wholesale <place_id> --offset <u> [--carry-radius u] [--cap u] [--keep-wet] --dry`:
   read the pieces laid, the band, the largest raise and lower, the source water area and what our water holds;
   then run it without `--dry`. Every source piece inside the footprint lands at the one transform and height; only
   actors, the source's water plane and levelled bases are left out (`ledger.jsonl` says why). A place that takes one
   part of its source (its plan's `differs`) adds `--take <u>`: only the pieces within u of the pivot are laid, and the
   ground and the source's walking mesh are carried for that part alone; the rest of the footprint stays ours.
3. `draft wholesale <place_id> --offset <u> --rooms`: the source's rooms with their door pairs and arrivals, landing
   where the source landed them (`place-rooms`). The baseline carries every door leaf and its frame as the maker set
   them, Nordic or not; only the pairs are ours ([place-doors](../place-doors/SKILL.md)). Each way out lands on the
   maker's own arrival, spot and turn, under the transform; only where that spot stands off dry ground or in a placed
   thing is it set a step out along the way, facing away, with `arrival_kept` saying so (place-doors, The arrival).
4. `draft wholesale <place_id> --offset <u> --walks <x,y>` (the hub: the place's middle or its landing): the source's
   walks carried as path rows.
5. Set `place.json` `wholesale.navmesh` to `"source"`: the build writes the source's own walking mesh inside the
   footprint (`place-streets`).
6. Each carried piece drawn as its maker drew it, on the mesh we ship: `python -m tools.places.own_bases moved
   <place>` lists each texture swap (a record's alternate texture: a shape's name and its place among the mesh's
   shapes, its 3D index) that lands on another shape because a mod of ours ships the piece's mesh with its shapes in
   another order (snow bark on a tree's branch cards as white planes, mud on a fire's burning logs). Cure every one
   before anything else with `python -m tools.places.own_bases moved --write`: a copy of the maker's record with each
   swap moved to its shape's place in the shipped mesh (`tools/places/reindex.json`), which the build stands in for
   every carried ref of it, each row keeping the maker's own texture set (copied into our plugin with the record) and
   only a row that names no set taking our clear set. The maker's row stays as it is; a piece is never removed or
   swapped out for its look. The draft check fails a place with a moved swap, and the build's read-back (the plugin
   check) fails a copy whose row names our clear set where its maker names a texture set, which draws the shape flat
   with no texture: build the place and read that check before calling the piece drawn right.
7. Commit the place files by path and look: `look <place> overview`, `survey`, sections across the edge band. The
   place should read at once as its source on our land.

## 4. Fit it to our ground by hand

A structure is a **unit** (`python -m tools.places units <place_id>`): a house with its platform, posts, steps and
what hangs on it, named by the place's own room its door leads to (`house.SeekhatEldersHut`, `house.hall`); a walkway, bridge or dock; a small unit (a boat, a
rack, a stall); a Hist with its roots, glands and crown (`hist.01`). Trees, rocks and roots belong to the ground.
The units table measures each on our ground (standing level against the ground under it, each foot against its leg,
each door sill, each join) and flags each fault by name; `units <place_id> --joints` lists every stair, ramp, bridge
and walkway end against what it meets. Every height and distance it gives is in game units, written down with its
metres ([place-system](../place-system/SKILL.md), The working method).

- **Every leg on the ground, every door clear of it**: one measure seats every structure, carried or ours, alone or
  one piece of a unit, whatever its seat rule (`free` too): `python -m tools.places footing <place>` reads each
  piece's mesh, finds its legs (its feet a step or more below the body of its underside: a tent's poles, a stall's
  legs, a lean-to's front poles, a platform's posts, stilts) and measures each leg's lowest triangles against the
  ground under that leg; a leg is seated when it meets the land (under water, the bed), another standing
  structure's top or walked surface within a foot's reach (a tent's pole at a scaffold deck's edge), or is set into
  one (a post in a rock or a deck), never a plant or a lantern; a leg more than the float tolerance over the land and
  seated on nothing is a fault, even when the piece touches a wall or a roof (a lean-to resting on a house still needs its front poles in
  the ground). A piece with no legs (a crate on a deck, a chimney in a roof, a lantern on its arm, a span between two
  decks) is held as a whole by what it rests on, is set into or hangs from, through a chain that reaches the ground. Whatever its seat rule, a piece or a tree left `free` with its foot above the land and nothing under it is a fault too: seat it on the land, or on what carries it, before the check runs.
  Every outside door's sill is measured against the ground at both jambs and the middle, on the sill line and two
  paces either side: ground over the sill by more than the door tolerance is a sunk building (a bank against an arch,
  a house set too deep), judged by its door, never by its floor, unless its source sinks it so, which stands. The two tolerances are Skyrim's own, measured over
  its villages (`footing --calibrate`, kept in `tools/places/footing_calibration.json`: a leg 56 units, a sill 8).
  The build runs the same measure on the game's own land as its `footing` check, so `tooling/check_my_place.sh`
  shows it before landing. Cure a floating leg by sinking the piece or its unit until every leg is in the ground
  (`look <place> sink <piece> --until-feet-buried --depth 4 --piece`), a sunk door by raising its house whole with
  its door, arch and deck, or by cutting the bank back with the land brush; never by stretching a post, and never by
  moving a door apart from its building: the door is part of the building and seats and sinks with it. A finding
  that is right as it stands (a post on a world rock the check does not read) is accepted only after looking, in
  `place.json` `draft.accepted_checks` as `{check: "footing", ids, why, still}`, `still` the path of the image it
  was judged from. A finding listed in the place's `footing_owed.jsonl` is owed, not failing, while it reads no worse
  than its row; when it is cured, delete its row in the same commit (the check reports a row with no finding left). A tree stands with its trunk clear of every other trunk.
- **Posts short of our ground**: a mud mound under them with the land brush, `look <place> land <x,y> <radius> <dz>
  --why "<why>"` (eased to nothing at the radius, inside the footprint, within the land bound `fit.patch_max`;
  carried ground is bounded by `draft.ground_cap`). Where a mound would need more, bring the unit down instead.
  Ground that meets a walkway's or deck's end a little below it (a sand heap at the end) is left as it is: the end
  takes a short plank steps piece (`place-streets`, The way up shows).
- **After any land brush**: every piece seated on the ground inside its radius (a jar, a crate, a plant) follows
  it: set each to the height its seat rule now gives (the draft check's `not seated` line names it) before landing.
- **A road or causeway over ground too steep to walk**: grade its bed along the course you lay by hand, `look <place>
  land <x,y> <x,y> [...] --grade --width <w> --shoulder <s> [--ends <z0>,<z1>] --why "<why>"` (level across, an even
  grade end to end, shoulders blended back to the ground; `place-streets`), never a row of round brush dabs.
- **A unit too high or too low**: sink or move it whole with the tool, never by editing rows (`look sink <unit> [u |
  --until-feet-buried]`, `look move <unit> dx dy dz`). The tool takes with it every row held by the building, found
  from the real triangles (a light on its fixture, a sign or banner with its rod, a window, a pot on its porch), and
  every door standing in it; what stands on the land beside it stays. Seat by sinking: nothing is stretched to reach
  the ground.
- **A building half in a bank**: judged at eye height from the street, never from a section alone (a section passes
  a house the eye reads as buried). Raise it whole until its body and door read clear of the bank, with a yard
  before the door, or remove it where the design does not need it (`place-design`). The door check fails ground in a
  doorway and a door with no standing room before it (`place-doors`).
- **A mound or hut meeting a rock along a straight seam** (the two meshes stop against each other in a hard vertical
  line): look at the source first (`look --source <source id> at <x,y>`): where the maker's own pieces meet so, it
  stands and is accepted with the still it was judged from; where our seating made it (a unit sunk or moved against
  a world rock), sink or move the unit whole until the rock's face takes the cut, or set a rock piece the place
  already uses over the seam, its foot in the ground. Judge it from the street at eye height; never stretch the mound.
- **A house seated as its maker seats it**: read the maker's seat in the house's own units, never in game units: a
  height over the ground divided by the piece's scale, ours by ours and the maker's by the maker's (Black Marsh's
  mud dwellings stand at 1.4, ours at 0.83, so a raw height compares two houses of different sizes). Measure from one
  datum on both, the entrance's origin, against the ground at its door. Black Marsh's mud dwelling entrance stands
  on level ground with its front foot at the ground or up to 20 under it, its door's foot further under. Ours are
  seated the same: the whole house sunk or raised in one stroke with `look sink` or `look move` (above), its door's
  arrival then set on the ground, until the entrance's front foot meets level
  ground along its whole width (`python3 -m tools.places.draft.doors` names a door left behind). The ground is
  never heaped against a house to meet its foot: a heap reads as sand piled at the door. Ground is changed under a
  house only where it may not stand lower (the waterline). After the stroke, every row seated on the ground nearby
  takes the height its rule now gives (the draft check's `not seated` line), and `tooling/check_my_place.sh` runs
  before landing. Never dig the porch down to the door, and never cut the ground round a door that stands on its own
  entrance's raised plinth: a walker steps up onto the plinth. The plinth (and any slab a building stands on) has its
  whole underside in the ground, read against the maker's own plinth by its real triangles (`footing`), no corner
  over a drop: a corner over a drop is seated by the building's stroke or the ground under it raised, never left.
  Then read each door's way out: the land in the first 3 m from its arrival climbs no more than a step (32) in a
  metre and two steps (64) in all (the door check's `its way out climbs`). Where it climbs more, grade the way the
  width of a path from the entrance's front foot up to the ground 7 m out (`look <place> land <x,y> <x,y> --grade
  --width 200 --shoulder 128 --ends <z0>,<z1>`), or seat the house at the height its approach gives; a bank higher
  than a land patch may raise takes steps (place-streets). A maker's house on falling ground set on our rising
  ground is said so in the row's `why`.
- After each change read `units --joints` again: every end that met before still meets.
- A flag that faithfully copies the source's own arrangement and reads as built is accepted with what was seen, in
  `place.json` `draft.accepted` `[{unit, flag, why}]` (a probe fault in `draft.accepted_faults`, `place-look`).
- Buried is physical: a piece is buried when nothing of it shows; posts and rock feet in the ground are fine.

- **Change the ground as little as possible.** The world's ground is generated with care; repaint or reshape it only
  where a check, a walk fault or a plain visible fault needs it, in the smallest area that does the job. Never paint
  over the world's ground to tidy it, and where a record's wording is only cosmetic, change the wording
  ([consistency](../../../docs/design/consistency.md)).
- **Ground that reads wrong** (a dry flat still painted as riverbed, a yard that should be bare earth): paint it,
  `look <place> paint textures` for the palette (the land textures the world and the source use here, most used
  first), then `look <place> paint <texture> --polygon x,y;x,y;x,y... [--size 384 --softness 0.6]` for an area,
  `--circle x,y,r` for a patch or `--stroke x,y;x,y;...` along a line, `[--brush soft|hard|scatter] [--strength f]`,
  always `--why "<why>"`; `paint --erase ...` gives the world's own ground back. A texture is named by key, editor id
  or one word of it (`river_mud`, `silt`). Each call is one stroke of the session (`undo` takes it back; `--view
  <view verb>` for a before/after; `commit` writes it to `paint.jsonl`). Choose the source's own texture for what the
  source shows there, else the world's nearest; no more than six textures meet in one 2048-unit quadrant.
- **Rock slabs standing in shallow water** that show a hollow, single-sided back from the bank are not pieces: they
  are the river bottom's underwater rock grass breaking the surface where the water is shallow (no ref of ours stands
  there). Paint the shallows `riverbed_edge`, which grows no grass, with a stroke along the channel kept to the water.

Enforced by the checks: every leg on the ground and every door clear of it (`footing`, the build's check of the
same name), nothing floating, nothing buried (`draft check`; `look probe --all`), the build's `seat`, `overlap` and
`land` checks, `seat <place_id>` reporting 0 refs moved.

## A place that moves

When a drafted place's site moves (the story or the owner moved the place's record), the place moves whole:
`python -m tools.places extract --ground <place_id> --force`, then `python -m tools.places shift <place_id> <dx> <dy>
[dz]`. Every outside row moves by the one vector (pieces, door landings, quest spots, walks, walking zones, paint,
people's outside stops, the fit, added buildings, the arrival point); the old site's land and clear rows are let go
and the ground, sap and clearance stages lay them again, then every piece is reseated. It lists the land and clear
rows made by hand at the old site: make again those still needed. Then `draft check --no-build` and a look.

## 5. Clear the world's plants

`python3 -m tools.places draft clearance <place_id>` clears a world plant rooted inside a placed thing, closer to a
building or door than the source's own plants came, or lying across a walk (`clear.jsonl`; the build's `clear`
check). A plant is also judged by its whole drawn mesh against each door: leaves, fronds or stems hanging in a door's
way in (its width and a shoulder either side, from its plane to two metres out, from just above the sill to over its
head) clear a world plant wherever it is rooted, and the draft check fails a place's own plant found so
(`tools/places/draft/doorplants.py`; `python3 -m tools.places.draft.doorplants <place_id>` lists them): prune it or
move it off by hand, then look at the door from where a player steps up to it. Run it again after buildings or doors
move, then look. Grass is no plant to clear: it grows from the ground's
texture at full density wherever a grass-bearing texture weighs anything above 0, so a walk's or a yard's grass is
cured by its paint, every grass-bearing texture exactly 0 on the triangles it touches (`place-streets`, the zero
set), and the build check names any walk or trodden area whose triangles still grow it. Every outside load door's
doorstep, from the door to where one steps out of it, is such a walk by itself: the floor of a porch or vestibule
whose door stands at its back is bare of grass once the door stands where its maker set it, with nothing painted by
hand. A plant rooted inside a porch is inside a placed thing and cleared with it.

## 6. Pieces kept as they come

The source's own pieces stay as they come, lit or unlit as the source has them, until the swap pass that opens
`place-adapt` judges each piece of another culture by eye and swaps what is plainly wrong; a piece added from elsewhere that is judged fine gets its looked-at verdict in
`newworld/places/nordic_review.jsonl` (`neutral`, with what was seen), which a copied room and the build's `nordic`
check both follow; Nordic signs (a Doomstone, a word wall, a shrine of Talos) never stand (the build's `nordic` check).
Nothing levelled is ever placed (decision 0035; the build's `levelled` check).
