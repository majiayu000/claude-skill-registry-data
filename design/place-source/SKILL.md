---
name: place-source
description: Find and judge a place's source - first what the place is on our ground and what its people build (site from our record, then the region's culture and look, rejecting at once any base that reads as another culture), then the test list, the same search every time (the mined index, the piece index searched deeply by words and by look, Skyrim's own places as Tropical Skyrim leaves them, the DLC, then Nexus; asset packs and a made kit only as research for the owner), each serious candidate measured and looked at outside and in its rooms, graded on site and on buildings apart, each option a base and its donors, always beside a real plan for the place placed by hand from whole components, answered to the owner in one fixed form with every statement marked measured, seen or quoted, and the choice pinned. Use when a place needs its source, when a source is questioned, and before a place is redrafted on a new source.
---

# The source

Step 2b of the place path ([place-system](../place-system/SKILL.md)). Before: the record read as the brief and the
promise list (`place-plan`, sections 1 and 2). After: `draft.plan` (`place-plan`, section 4), then the ground and
the baseline (`place-site`). This skill alone owns finding a place's source, judging it, choosing between a carried
source and a place placed by hand from components, and pinning the choice. It relies on `place-look` for eyes,
`place-design` for a settlement laid out again, and `place-site` for our ground.

Every step is done, in order, for every place; a step with nothing to say writes that it found nothing and why. Work
goes in the place's notes (`newworld/places/<place_id>/notes/source.md`), written as you go, so a successor picks up
where you stopped. Each statement in the notes carries how it is known: **measured** (a tool's number or a record
read, with the command), **seen** (a still, with its path) or **quoted** (a ruling, the lore or a mod page, with its
source). A claim from another agent's report is checked against its evidence before it is written as yours.

## 1. What the place is, from our record

Before any candidate is opened, write two short paragraphs. Nothing is graded against a list written after the
candidates were seen.

1. **Site.** From our place record (`newworld/story/data/db/place.jsonl`, its region's rows, `story/lore/<place>.md`)
   and our ground: what the place is as a settlement before any building. A coastal estuary port, a walled town on a
   ridge, a stilt village over a channel, a temple city round a square. Its water and what moors there, its slope,
   its walls and gates, its spine (main street, quay or square) and its ways in. Read our ground at the position:
   `python -m tools.places site <place_id> [--at x,y] [--radius m]` (relief and the record's faults),
   `python -m tools.places look <place_id> overview` and `look <place_id> section <x1,y1> <x2,y2>` for where the water
   lies, how steep, which side the roads come in. For a ring-by-ring share of land and water round a point, read the
   place's ground bundle (`out/places/bundles/ground.<place_id>/spaces/exterior/terrain.f32` with its
   `terrain.json`) in a few lines of numpy; no verb gives it. `site`'s faults are notes on our record and the world
   build, never a pass mark: a carried place brings its own ground as a local patch (`place-site`). Sizes in the
   record are rough; a source is never ruled in or out by a size alone.
2. **Culture and look.** What the place's people build: `python -m tools.places style <place_id>` prints its
   building style (what they build, materials, form, reference, the held mods that carry it, and its grounding),
   read from the place's own row, else its kind's (a ruin's builders), its culture's, else its region's
   (`newworld/sources/styles/building_styles.jsonl`). Then what the region reads like: `region_note` (aspect look),
   `region_material.jsonl`, `region_atmosphere.jsonl`, and the owner's rulings on the place or region
   (`tooling/rulings_recall.py "<place> <region> look architecture"`, the place's `rulings.jsonl`). Write the look in
   words he could test against a still: materials, roof forms, the landmark building, what stands at the centre
   (for an Argonian temple town, a Xanmeer and a Hist on its square). The style's held mods are the first search
   for buildings (section 3). Where a ruling or the record makes this place build otherwise than its style says,
   its own row is added to the styles file (`place-research`), never written only here.

Any candidate whose buildings read as another culture (Nordic halls for an Argonian town, Imperial stone for a
Xanmeer city) is rejected as a base at once, however good its rooms; it may still give donors whose look fits. The
Nordic rule ([0006](../../../docs/decisions/0006-black-marsh-immersion-nothing-we-add-is-nordic.md)): a carried
building keeps its maker's pieces; nothing we choose for what we author is Nordic, doors and hatches apart.

## 2. The test list

Then, from the record, the lore and the promise list, in this order:

1. **Buildings and rooms.** Each kind of building the place needs (seat of rule, temple, inn, trades, homes,
   barracks, docks, warehouses) and the rooms the quests name.
2. **People, gives and traders.** How many, which races and sexes (`python -m tools.places demographics <place_id>`),
   each `place_give`, each trader and service.
3. **What each quest and story needs.** Every row of the promise list, its quest states among them.

## 3. The search, the same way every time

Write down each search made, so a reader sees what was covered. In this order:

1. **Source places we hold.** `newworld/sources/source_match/source_place.jsonl` (each source's kind, interiors,
   residents, buildings, footprint, culture tags and description: the index to read), the place's ranked matches in
   `place_source.jsonl`, and `python3 -m tools.places search query "<kind of place>" --limit 30` with the list's words
   and their synonyms.
2. **The piece index, deeply.** It scores two halves together: a text embedding of each piece's names, editor id,
   model path and descriptor, and a CLIP vector of each model's thumbnail, so a query finds a piece by what it looks
   like. Search it:
   - by culture and the look words of section 1 (`search query "aztec stepped pyramid"`, `"xanmeer wall"`,
     `"carved stone temple stairs"`), by material (`"mossy limestone"`, `"cypress plank"`), by kind of building
     (`"stilt house"`, `"warehouse"`, `"shrine"`), each with `--kind` where it narrows;
   - `--look` to print each hit's thumbnail, and `search sheet "<text>" --n 48 --out <png>` (or `--keys K ...` for a
     held piece and the hits round it) for one contact sheet of 48, read by eye, never by score;
   - `--scope source --source-id <id>` for what one source holds, which shows the whole buildings and kits it can
     give as donors; `search palette` for signs and banners.

   Reuse is right: a piece, a kit or a building used in another place may be used again. Two places are clones when
   their base, layout and landmark buildings are the same, not when they share pieces.
3. **Skyrim's own places as our load order leaves them**, then the DLC (Dawnguard, Dragonborn), read from the winning
   records (the last plugin that overrides each form; Tropical Skyrim and the Unofficial Patch among them). A vanilla
   place as Tropical Skyrim leaves it is a full candidate: look at it in its tropical textures (section 4) before
   anything is said of how Nordic it reads, and say in a sentence he can test why its look fits the region or not.
   A mod that expands a vanilla place (a bigger Dawnstar) is part of that base and gets its own source row.
4. **Nexus**, by `tooling/nexus_search.py`: by descriptor (port town, walled city, stilt village), by look and
   culture, by their synonyms and the lore's names, and by the big authors of place mods. A mod new to us is read
   before use: its permissions, and any clause against use with AI (`tooling/ai_clause.py`; where its pages refuse
   the tools, the API's description is read and the permissions page is put on
   `docs/research/licences-reading-list.md`). A mod is a candidate by a source row alone; its row in
   `mods/dependencies.json` and credit in `mods/sourcing-register.json` come when it is chosen, since every
   dependency row is laid on the play machine.
5. **Beyond mods**, only when no held or Nexus source gives the culture's look: asset packs whose licence lets them
   ship in a free mod, and a small kit made for us. This is research for the owner, written as an option with its
   licence quoted and its cost; nothing is bought, downloaded for use or made without his approval, and art only as
   [nw-art](../../../docs/phases/nw-art.md) schedules it.
6. **What is taken.** For each candidate, which places use it as their base (`place_source.jsonl`, the `JUDGED`
   table in `tools/places/sources_match.py`). Two major cities never share a base; any place may take buildings,
   quarters and kits of another's source as donors, mixed and matched.

Black Marsh & Valenwood's places are poor sources as a rule; a place another mod can give is drafted from that mod,
and how a piece is used is read from another mod first.

## 4. Each serious candidate measured and looked at, outside and in

A candidate is serious once its site or its buildings could meet the list, and its look is not ruled out by
section 1. Donor buildings are looked at the same way. For each:

1. **Its bundle.** `python3 -m tools.places extract <source_id>` takes a row of `newworld/places/sources.jsonl` or
   `newworld/places/sources_mined.jsonl`. A place with no row (a Skyrim city's walled worldspace, a mod not in our
   stack) gets one in `sources.jsonl`: `source_id` (`candidate.<name>` for one under evaluation), `title`,
   `plugins` (the load order to read, the candidate's plugin last), `worldspace` (`<plugin>:<form id>`), `areas`
   (`[{"x", "y", "r"}]` in game units round the centre) or the cells, `follow_doors: true` so its rooms come with
   it, and `notes` saying it is a candidate; a plugin not in the stack is read from
   `out/places/catalogue/plugins/<name>/`. Check a city's pin is its walled worldspace, not only its location
   cells, or every count is wrong. Extraction, look daemons and place checks share the heavy lock: run one
   extraction at a time, read `python3 -m tools.places.heavy_lock status` first, run long ones in the background
   under `tooling/job_guard.sh`, and stop your own look daemon with `look --source stop` when done.
2. **Measured.** `python -m tools.places look --source <source_id> units --ring <radius_m>`: houses with rooms
   (each room's name and size), beds, work stations, docks and boats, walls, towers, shrines, farms, the pieces by
   class and by culture (Nordic, Imperial, orc, Dunmer, Argonian), the people and their roles. Plugins not held are
   read with `tools.argonia_world.esm`.
3. **Seen outside.** `look --source <source_id> overview --ring <radius_m>`, `at`, `section` and `survey`, and stills
   along its streets at eye height. Read each still cold, as a stranger would, before judging it against the list
   ([place-look](../place-look/SKILL.md)).
4. **Seen inside.** `look --source <source_id> in <room> overview` (the room by its cell id or the name its door
   shows; `units` lists them): from above with the ceiling cut and from its door at eye height, the source cell as it
   stands, as place-look shows a copied room; every view verb works there. In the studio the same rooms open from
   a door on the Source side (Go inside), once the candidate is in the `similar` list of the place's `place.json`.
   For every serious base and donor building, write of each room: furnished or bare, lit or dark, whose culture, and
   whether it matches the outside.
5. Every serious base and every donor building is seen, outside and in, before the answer is written; the answer
   has no place for what was not looked at. A candidate that will not load is made to load (its mod fetched and
   given a source row, the piece that fails to convert fixed or reported to the lead as a tool fault the same
   hour), and one that truly cannot be seen is left out of the options. A tool gap is written only after the
   tool's help and code were searched for it.

## 5. Graded on look, site and buildings, apart

Three grades per candidate, each good, fair or poor, with a sentence of evidence:

- **Look**: does it read as the culture of section 1 in its stills, inside and out? Poor rules it out as a base.
- **Site**: does its siting, water, slope, walls and spine match section 1? A walled hill town is poor for a coastal
  estuary port however fine its buildings.
- **Buildings**: is there a room behind each door, is each room the size and material its outside promises, does
  each door fit a person, do fronts face streets, how many shells are shut or stand alone?

Then the **share kept**: of the building pieces inside the ring (from `units` by class: buildings, walls, docks,
ruins; trees, plants and clutter are not counted), the share that stays as made (kept, relabelled or moved whole)
against the share swapped or pruned. Count it from `units` with the culture split; say the count's inputs. Under
half kept sends the choice to the hand-placed option (section 7). The grades size the adaptation: good is light
(swaps, a few prunes, rooms furnished for our people); fair re-plans some buildings and adds rooms to shut shells;
poor designs the settlement again (`place-design` in full) before any building is touched.

## 6. Each option written as a plan

An option is a base and its donors:

- **Base**: the source carried whole, which part of it (its footprint, a carry radius round the one structure or
  layout worth keeping), its grades and its share kept.
- **Donors**: each addition (a building with its rooms and door pair, a quarter, a dock, a wall run, a kit) with the
  source it comes from; another city's source may give them. Mixing donors is how two places sharing pieces stay
  unlike each other.
- **What the list still lacks** after base and donors, and which skill adds it.

## 7. Always beside it, the place placed by hand

Every answer carries the option of the place **designed and placed by hand from components**, written as a real plan:

- **Its centre**: the square, quay or spine the place stands round, on our ground (`place-design`).
- **Its whole buildings**: each one named with its source, lifted with its door pair and its furnished rooms, and
  placed as its author made it to stand: doors as designed ([place-doors](../place-doors/SKILL.md)), each piece used
  for what it was made for, nothing Nordic chosen for what we author, and never a new building made.
- **Its kit pieces**: what is built from a held kit (walls, stairs, platforms, a Xanmeer's tiers), found in
  section 3.2, and built by hand by [place-kit-structures](../place-kit-structures/SKILL.md).
- **What it owes**, each with its skill: layout and functions (`place-design`), placing on our ground
  (`place-site`, `place-look`), rooms with their door pairs (`place-rooms`, `place-doors`), streets, ways in and the
  walking mesh (`place-streets`), routines and furniture (`place-npcs`, `place-dressing`), light (`place-light`).

Weigh it against the best carried option: it wins when the best carried base keeps under half, reads as another
culture, or its site is poor, while the components exist. A carried base gives free what this option must make (the
source's ground shape, walking mesh, walks and patrols, routines on furniture, ways in): count both. It is chosen at
a first draft or a redraft on a new source; a drafted place is changed narrowly (`place-change`).

## 8. The answer and the pin

The answer, returned to the lead with the number of the owner's issue it belongs on, short enough for one comment,
written to the owner's writing rules (`story/design/owner-bar.md`, "Writing"). Each statement ends with how it is
known: (measured), (seen) or (quoted: <source>).

```
<Place>: <its site, one sentence>. Its people build <the look, one sentence>.
Option A - <base> plus <donors>. Look <grade>, site <grade>, buildings <grade>, about <n>% kept. Rooms: <what they are>. Owes: <skills' work>.
Option B - ...
Option H - by hand round <centre>, with <whole buildings and their sources> and <kit>. Owes: <skills' work>.
I recommend <letter>, because <why its look and site fit, a sentence he can test against the stills>.
Record changes the ground forces: <each, or none>.
Reply with the letter, or say what to change.
```

Where the owner has ruled, or the choice is the drafter's call (a minor place), pin it:

1. Add the place to the `JUDGED` table in `tools/places/sources_match.py` with the reason, then
   `python -m tools.places sources-match --pin <place_id>`; set `place.json` `source_id`. Never edit the match files
   by hand. A major city's base is checked against `JUDGED` before it is pinned
   (`test_major_cities_never_share_a_source`). For the hand-placed option, pin the source of its main components and
   write `hand-placed` in the plan's `source` line. A chosen mod gets its dependency and register rows.
2. The plan's `source` line (`place-plan`, section 4) carries the source, why, its grades, the share kept, the
   adaptation the grades imply, and its donors.
3. Where a source another place uses is taken, the place laid later writes its `differs` entry (`place-plan`,
   section 3).
4. When something must change to fit, change the cheapest thing with the fewest knock-on effects: a source note,
   then a minor record, before a main-quest text or a drafted place. Where the record clashes with the ground, the
   record changes (by `place-research`); the place is not moved.
