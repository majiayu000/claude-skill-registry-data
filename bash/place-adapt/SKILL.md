---
name: place-adapt
description: Adapt a carried source place to what our record says the place is - first a like-for-like swap pass by hand (pieces plainly of another culture swapped for held ones that fit the place, found by the piece index and judged by eye), then relabel what serves a new use, prune what only makes sense for the source's kind, move what belongs elsewhere on our ground (boats to our real water), and add what the record and stories need that the source lacks (a building with its rooms from one other source, placed where it can be walked to). Use after the baseline is laid and whenever a source thing does not fit the record.
---

# Adapt to the record

Step 4 of the place path ([place-system](../place-system/SKILL.md)). Before: the baseline fitted to our ground
(`place-site`) and the settlement's design (`place-design`), whose table says which shells are removed, opened or
given a new use; a source graded good needs little of what follows, a poor one all of it. After: rooms, walks, people and quest spots (`place-rooms`, `place-streets`, `place-npcs`, `place-story`).

The source already works as a place; the adaptation makes it **our** place. Go round it group by group, looking
(`look survey <unit>`, `at`, `at --stand x,y` at eye level), with the record open, and give each group one verdict; record it in `draft.plan` as `kept` (as built, relabelled
or moved, the `why` saying which) or `dropped`.
Write the reason per group in the place's notes.

Work from the promise list (`promises.jsonl`, made by `place-plan`): each row shown `kept`, `relabelled` or
`added` is delivered here, and its `verdict` turns `built` with the refs that show it.

## First: the swap pass

Where a piece (a building, a frame, a leaf, a fixture, a piece of furniture) is used in more than one mod, how and where it is used (its leaf, offset, scale, setting, what stands with it) is read from a mod other than Black Marsh & Valenwood first; Black Marsh & Valenwood's own use of it is followed only when no other mod uses that piece. A carried building keeps the doors and pieces it ships with or is designed for, in the place they belong.

The first thing done to a carried source, outside and in every room, before any other verdict: pieces that plainly
belong to another culture than this place's (Nordic, Imperial, Orcish, Dwemer: fur beds and fur-covered bedrolls,
Nordic furniture, banners, some torches, lanterns and lamp posts, a fair's striped pavilions, bunting and shields,
wire and picket fences and rails) are swapped by hand for pieces we already hold that fit who lives here; a market
stall or stand we keep or lay is the place's own culture's. A source's banner or sign that says the wrong thing for our place (another power's banner,
a Nordic shop board) is swapped for the piece of the sign palette that says the right thing at its scale (the
banner of the faction that runs that spot, a trade's mark or banner where that trade is plied, a household's
hanging), or goes where nothing belongs there; a piece is swapped in only for what it was made for, its `made_for`
in the piece index, never as dressing (`search palette`; `place-signs`, Banners and signs). It is judgement, done looking, never a table or a script
run over the place. A carried building keeps its own fabric in the place its maker put it, Nordic or not, and its
doors exactly as designed, part of the building; the swap pass touches only loose pieces (decision 0006;
[place-doors](../place-doors/SKILL.md)).

1. Know the place: its record (`place_card`), its region and culture (`place` and `region_people`), who lives there
   by race (`python -m tools.places demographics <place_id>`), its people and their wealth (`place-people`). A Naga camp, a forest-green market town and an Imperial levy post want different
   pieces.
2. Survey: `python -m tools.places swap <place> survey [--space <room>] [--sheet]` lists every base with its count,
   kind, size and the culture it reads as, foreign ones first, and draws them on one contact sheet. Look at the
   suspects in place: `look <place> [in <room>] at <piece> --eye`.
3. For each piece that is plainly wrong, the candidates: `python -m tools.places swap <place> candidates <piece>
   [--space <room>] [--text "<what it should be>"] [--tol 0.6] --sheet` gives the held pieces of the same function
   (a bed for a bed, a bedroll for a bedroll, a light for a light, a basket for a basket) and like size, native
   first, never a foreign culture, on one sheet beside the original. Read the sheet; choose by eye for this place
   (King of the Murkmire's rustic set for a camp or a poor hut, its finer set for a rich house, a paper or woven
   lantern for a candle lantern, a hay bedroll or a cloth mat for a fur bedroll).
4. Swap it: `look <place> [in <room>] swap <piece> <base> [--same] --why "<why it fits>" --view at <piece> --eye`.
   The piece keeps its id, so whatever names it (a bed a person sleeps in, a work spot, a quest spot, the owner's
   open session) stays right, and its pose, owner, flags and seat; the new mesh's underside is set where the old
   one's was. Read the answer: the footprint before and after, what the new mesh cuts into (move or turn it till
   nothing is listed), and a lantern's light carried with it. `--same` swaps every piece of that base in the space at
   once.
5. Look at the before and after, and at the room or group as a whole: does it now read as this place's?

**Beds.** No bed of the marsh wears fur. A fur bed or fur bedroll is swapped for a bed without fur of the household's
wealth band (`place-people`) and its size; `swap <place> candidates <bed> --wealth <band>` lists them, the original's
size first. Ours are the held frames with their pelt cover repainted in held plain cloth, or cut away to the straw
mattress (`own_bases.BEDS`). Vary the cloth from house to house so a town's beds are not all one colour. Following the
soft-goods ladder (`docs/design/room-goods.md`), village, raft and Root-Folk households take the undyed covers (the mat
cloth and natural burlap). Town households take dyed covers: green and blue, with burgundy for the upper bands and
for houses that trade with the Empire.

| Household | Single | Double |
|---|---|---|
| Rich (a council house, a Xanmeer, a rich trader) | Xanmeer stone bed in burgundy, green or blue (`ArgoniaOwn.esp:000A40` to `000A42`) | Xanmeer double (`000A44` to `000A46`) |
| Middle (a stilt house, a craftsman, a guard post) | the rustic log bed in mat cloth, natural or green (`000A50` to `000A52`); King of the Murkmire's plank bed in natural, burgundy or blue (`000A48` to `000A4A`) | rustic double (`000A54` to `000A56`); plank double (`000A4C` to `000A4E`) |
| Poor (a fisher's hut, a camp, a servant) | the Ashlander cloth sleeping mat (`CampNewZainab.esp:000036`); the hammock: Journey to Baan Malur's hammock static (`SOMRHammockLegs`, or `SOMRHammock` hung between posts) with `ArgoniaHammockBed` (`000A10`) at its origin; a bare frame, straw mattress and pillow (rustic `000A53`, plank `000A4B`) | bare rustic double (`000A57`), bare plank double (`000A4F`) |
| Dunmer (a Dunmer household of any band) | Solstheim's Dunmer bed (`SolstheimExpand.esp:07AD0B`) | Solstheim's Dunmer double (`SolstheimExpand.esp:047957`) |

Keep what is nearly fine; prefer a Tropical Skyrim version where there is one; take an easy swap; never laboriously
replace (decision 0006). A Nordic sign (a Doomstone, a word wall, a shrine of Talos) always goes. The swaps a new
place's baseline seeded from `newworld/sources/dressing/swaps.json` (`place-plan`) are looked at in place like any
other piece and reverted where they do not fit. A swap that would serve every place goes into that table with what
was seen.

## The verdicts

- **Keep as built**: what the record's look and promises name, or what such a place plainly has. Most of the source.
- **Relabel**: a thing that serves a new use keeps its pieces and gets the new use with its clutter and people's
  spots (a dock across dry mud kept as a low boardwalk; a dock that serves as a market platform). Nothing moves.
- **Prune**: what only makes sense for the source's kind or the record does not support: boats afloat on dry ground,
  fishing markers over mud, a mine, a smelter where the record has no smith, a lived camp's traps, a quest dungeon's
  scripted things, a piece standing inside something we add, and a piece that only makes sense with one the
  footprint or a prune left out (a gate with no fence or wall either side, a doorway, arch or gate frame with a wall
  a step behind it that no way passes through, which is pruned or opened, judged by walking through it, a gatepost,
  a hitching rail with no road,
  a sign for a pruned shop, a marker that served the source's own guards, patrols or quests and that no person,
  patrol, door or quest of ours uses). `look delete <thing>`; a whole structure goes with its doors, rooms and what
  hangs on it. After each prune, look at what stood with it for such orphans.
- **Swap**: done first, by the swap pass above; a boat stop's boats are the travel network's native ones
  (`io.stop_boats <place>`: reed-covered plank river boats, the 25 m barge for a ferry or freight stop).
- **Move**: what belongs on our ground somewhere else in the place: boats, jetty and weirs to our creek; a shell that
  hides the Hist's pool. A unit moves whole (`look move <unit> dx dy dz`), then is seated (`place-site`).
- **Add**: what the record and stories need that the source lacks: a building and its rooms, a cage, a jar stack, a
  trophy pole, market stalls, a footing rock, a flight of steps (`look steps <deck> <point>`), a single piece (`look
  place <base> <x,y[,z]> [--scale s] --why "<why>"`, `look duplicate <thing> --why "<why>"`). Take additions from the place's own
  source first, then one other source of the same culture; nothing levelled, no Nordic sign. A thing made of several
  models is added as one unit, whether its source sets it (a ship's hull, masts and rigging: every model at the
  source's offsets turned with the first) or it is put together here (a weir: its fences, the walk laid along them,
  what lies on the walk and hangs from it): each piece that rests on another is placed with `--within <the one
  under it>`, and every piece is given one `unit` (a `ref.move` of its `unit` through `look <place> op`), so it moves
  as one after, in the look session and in the studio (`draft check` holds them together).

Loose things are placed by relation, never by coordinates: each stands against, on or under what it belongs to,
seen at eye level. A wood pile against a tent's back or by the fire or chopping block it feeds; a bedroll inside its
tent or under its fly; reed bundles heaped against the shed or stall where they are loaded, crates and barrels in a
group against a wall. A heap is made by hand: each piece its own turn, some leaning on or laid over another (`look
place --within <the one under it>`), never a row at even spacing with one turn, and never alone on open ground or
in a way. Growth hung on or laid over a structure (moss from a walk or a fence, vines, a drying net) is placed the
same way: a clump or two where the eye falls, at the middle or by a post, each its own size and turn, never repeated
along the structure's whole length. `python -m tools.places interiors <place> check --session` names every loose
thing standing alone (nothing within about a metre, fewer than three together) and every ruled row of one base;
mend each, then look again. When a unit moves, its loose things go with it by the same shift and turn, and are
looked at again after. A hostile's camp, a hide, or anything the story needs unfound is moved or added by
`place-story` (Who sees what): far from the place's people and out of their sight.

Every keep, move and addition stands off the world's road and the place's walks (`place-streets`, Walks first):
what the source pitched on a line our road now takes moves off it as the unit it is; an addition is sited beside a
walk, never in it.

## A place sharing its source

A place laid after another on the same source carries out its plan's `differs` entry (`place-plan`): its prunes,
additions, dressing and people's spots; `look <place> versus <other>` at hand-over only confirms it.

## An added building

A stone structure that no source holds whole, built from a held kit, is `place-kit-structures`'s.
A building the record or a story needs (with its rooms) comes whole from one other source that has it, laid as that
source lays it: a `draft.add` row per piece, the body first and each piece set on it with `on` and `dz` at the
source's offsets and turn, the door in its own frame carrying its `room` (`place-rooms`, `place-doors`). Every piece keeps its source's own scale
(a row with no `scale` takes the scale the sources place its base at): the source's offsets were measured on its
scaled pieces, so a house laid at 1.0 under a door at the offsets of a 1.3 house leaves the door above the eave and
proud of the wall. The source's scale holds unless the door arithmetic below says otherwise; then the body and all
that stands on it (storeys, lean-tos, frames and their leaves) take the chosen scale together.

**The door arithmetic: its scale against a person.** The opening's height and the headroom over the way in grow
straight with the house's scale: read them at one scale (`look <place> doors <door>`) and solve for the scale at
which the mouth is the door's 176-unit leaf plus up to 24 and the headroom over the way in is 144 or more, as
Skyrim's houses stand a person (128 units). The whole unit takes that scale, frame and leaf with it. Its door, frame
and pair go with it as part of the building ([place-doors](../place-doors/SKILL.md)).

**Site it by whether it can be walked to**, beside the place and joined to it: its door faces the place, the ground
from its arrival to the nearest walk is no steeper than a walk (a ramp graded with `look land` where a short rise
needs it, its banks dressed with rock), never flat ground the walks cannot reach. After placing it, `look walk
<its door> <the place's middle>` and look from the place at eye level: it reads as part of the place, not out on its
own.

## Landmarks seen from afar

A place's landmarks are what a traveller sees of it before arriving: its namesake and its heart, read from the record
(`newworld/story/data/db/place.jsonl` `summary`, and the place's promises). Every living Hist of the place is one,
with each of its quest-state variants (sick, dead). So are a Xanmeer or council house, a gate or tower the record
names, the largest structure of a place that has no Hist, and a ship or barge moored at a landing. Mark each such row
in the place's exterior `refs.jsonl` by adding `visible_when_distant` to its `flags` (a thing we added: in its
`draft.add` row's own `flags`, so the add stage keeps it). It is the reference flag
Skyrim sets on its own landmarks. The build writes it to the reference, the parity check holds the plugin to it, the
studio's unit list shows it, and the LOD plan (skill `world-lod`) gives the reference its far levels. Mark only what
the approaches show, a handful a place, never clutter. A landmark inside a room fails the parity check.

## Every change is tested

After each verdict ask what it could break: a joint that met (`units --joints`), a door that landed, a walk across
it, a person's spot on it, a quest spot by it, a road or walk it now stands in (`look probe --all`, `ways`), and the
plants round it. A plant is judged by its whole mesh, never its trunk: its boughs and fronds may pass through a
tent's cloth or a hut's wall that its trunk stands clear of. The overlap check reads every tree and plant against
every walled body (a tent, hut, house or longhouse) on both real meshes and names each whose points pass into the
body between its floor and roof (`outline_overlap.branches`); `draft clearance` takes the world's plants off what we
lay. Cure such a finding by moving the plant, or taking a carried plant out, or by moving the body, then look from the
wall's side at bough height. Look again from two sides. Commit the session (`look commit -m "<why>"`) group by group.
