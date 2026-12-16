---
name: place-grounds
description: A place's outdoors beyond its buildings - bare ground at the feet of what stands on it, each living Hist's sap pool and its torchbugs, the stations a trade works at and a promised shrine's Hist, and the things that stand outdoors. Use when a sap pool, a station, a shrine, bare ground or an outdoor thing is placed, judged or missing.
---

# The grounds: sap, stations and things outdoors

Stages: `sap`, `stations`. Part of step 9 of the place path ([place-system](../place-system/SKILL.md)); each stage runs on the place as it stands and is then looked at.

## Bare ground

The game grows grass from the land texture, not from placed plants, so clearing plants never keeps it from growing up
through a deck's planks, a stair's treads, a fire or a bedroll. `python3 -m tools.places draft bare <place>` paints
the grassless twin of the ground the piece stands on (the same picture, no grass, as Skyrim clears its camps; the
place's street texture only where the ground has no twin) (`paint.jsonl`, rows `stage: bare`, `under: <ref id>`; a
kept row of the agent's takes the twin on the next run) under every deck,
platform, floor, stair or step run, fire set, brazier, hearth, bedroll and sap pool, from the piece's real triangles projected
to the ground, 1 m beyond them, out to every land vertex that footprint reaches. A deck whose lowest floor stands
higher than the tallest grass the place's land grows (measured from the grass models and their height range) shades
nothing a player sees growing through it and gets none; nor does a piece under paint a hand laid there. A land
quadrant carries six textures: the stage asks the place build's own land rule, and where a twin would push a painted
texture out of a quadrant (a corner it leads at counts), that row takes a grassless texture the quadrant must carry
anyway, else the street texture; a line `bare: cell ... still cannot keep` after a run is a quadrant to repaint by
hand with fewer textures before the place is built. Run it after
such a piece is added, moved or swapped; it adds a row for a new piece and keeps every row that stands. Judge it with
grass drawn as the game draws it (the studio and `strip` grow no grass where grassless paint holds the ground).

## Hist sap

Every living Hist has a still pool of its own amber sap at its roots: our `ArgoniaHistSapPool` (vanilla's round
puddle) carrying our water type `ArgoniaHistSapWater` (tools/places/own_bases.py), in a bowl the `sap` stage digs
(`land.jsonl` rows `by` "sap"): the surface a few units under a level rim, the floor falling smoothly to 64 units at
the middle, so the water has depth to shade. Never on open water: a Hist standing in our water has its pool on the
nearest dry bank at its foot, or none (place.json `sap.none`, and the draft's plan says how the place shows its
sap). A pool placed by hand on the trunk is kept, and so is one at the tree's foot whose sap reaches the trunk (where
roots or rocks hide the trunk's own ground, bring the pool out to the side the player comes from). A Hist built of
a crown over trunk bases is one Hist with one pool. A sap water is never fully opaque (it reads as a flat plate
laid on the ground: keep its opacity below 100, with some reflection), and a Hist whose model carries a flat root
plate is sunk until that plate lies under the ground, measured from its real triangles. Run `sap` after a Hist is added, moved, swapped or dies. `draft
check` fails a living Hist with no pool that `sap.none` does not list. How the pool must read in the game, and which
field to change if it does not: [dressing](../../../docs/design/dressing.md), Hist sap.

A Hist whose minder or sap-seller draws its sap has a tap: Skyrim's `dunSleepingTreeSapSpigot` (Skyrim.esm:0E1FC1),
driven into the trunk or a root over the pool, facing where the minder stands, at about twice its size on a big tree.
Place the vanilla spigot; the build swaps it at every place for our `ArgoniaHistSapSpigot`, which hands out our own
drink, Hist Sap (`own_bases.py` HARVESTS and POTIONS), never the Sleeping Tree's.

Where the record, its people or a quest say eggs are kept or hatched at the Hist (an egg-pool, hatchlings at the
pool), the pool holds them: King of the Murkmire's `ArgonianEgg*01` (Pale, Bronze, Black, Blue, Red) at scale 1.3
to 1.5, tilted on their sides as Seekhat Yol's hatchery lays them (rot x about 2 to 2.7, y up to 1), their middles
at the sap's surface so each shows a dome over the amber, a hand's breadth apart over most of the pool; and on its
rim a few `ArgonianEggNest01` (scale about 1.9) with an egg or two in each. The size of the clutch says whose it
is: a town's egg-pool fills the pool, a small warden's or a camp's clutch keeps to one side of it. Each egg is
probed: one over the pool's deeper middle is sunk until its feet are in the sap. The tree-minder or the egg-tenders
the people rows name are the eggs' keepers (`place-people`), and an ending that kills the Hist takes the eggs with
it (the quest's dead-tree state).

Every living Hist and every sap pool has torchbugs at night: Skyrim's `critterSpawnInsects_ManyNocturnalOnly`
(Skyrim.esm:0D96C3; torchbugs and luna moths from 20 to 23 h, three each), as a swarm: torchbugs come in large-ish
groups, never a couple. A Hist or its sap pool has five spawners (fifteen insects, Skyrim's largest firefly gathering
within 21 m), placed by hand as exterior rows 4 to 12 m from the trunk and spread round it a few metres apart, over the
pool or at its rim, by a root or a tree, never on a street, a walk or a door's threshold; any other torchbug spot of a
place has four spawners within 12 m (twelve insects, above Skyrim's top spots of about ten). The world gives the wild Hists theirs; a place's Hist stands on ground the world keeps clear, so
its torchbugs are the place's own. `draft check` fails every Hist or pool with fewer than five within 12 m, and every torchbug spot with fewer than four
(`python -m tools.places.draft.torchbugs list <place>` lists them) unless the place's `torchbugs_owed.json` lets it
stand with a reason (`{"finding": ..., "why": ...}`, for a Hist whose ring holds no free spot); a place that adds
them runs `owe` to drop the cured row. The places' writer rings each insect spawner with four of Skyrim's critter
landing markers (torchbugs fly only to a listed plant or a marker within 14 m, and Skyrim's list holds none of our
plants), and builds every critter spawner as the world file's copy of it that spawns in rain too (Skyrim's own starts
nothing in rain or snow, and Black Marsh rains a third of the time); the row names Skyrim's spawner, the writer does the
rest, and the place's `wildlife` check fails a spawner left on Skyrim's. So a spawner row needs nothing more. Each Hist and pool given torchbugs goes on the place's `STATE.md`
in-game list, seen at night as `place-walk` says for night critters.

A place's small life by day is insects and birds: Skyrim's own critter spawners of the region's day kinds (bees,
dragonflies, flesh flies by fish and meat, Skyrim's circling bird; frogs and mudskippers at water), set as exterior
spawner rows on open ground or over water, never in a doorway, seated by their rule (60 over the ground, or over a
deck; a bird 900 over it). Calm animals are not a place's: they are the countryside's between places, laid by the
world's ecology (`world-build`). Each point of the place's walks has day life within 78 m, and each way in (its arrival
and each road's threshold) a day critter spawner within 20.5 m (Skyrim's median round its villages), the place's own
rows or the world's; `python -m tools.places check <place>`'s wildlife check fails a walk point or a way in without,
names the first, and counts night-only spawners for nothing by day; a way in the place's `critters_owed.jsonl` holds
waits for its agent.

A pool the record's look promises that is not a Hist's (black mud, a still pond) is the same puddle outline with the
water type that reads as it (Skyrim's `WaterPuddle`, `PuddleWater`, near black, for black mud), set by hand as an
exterior row seated `stilts` on a flat low spot between roots, clear of streets, houses and the water line.

## Stations and a shrine

- The `stations` stage adds each promised crafting station the source lacks by the person who works it, as Skyrim's
  towns do (the smith's yard as Riverwood's outside the smithy, the alchemy lab with the apothecary, the enchanter
  with the spell trader, the cooking pot at the inn), from bases carrying the station's keyword in the place's style
  (`draft.style_order` for a place of another people). The place's own outdoor station is worked before one added in
  a room. Look at each (`stations.added`); move one with `draft.add` and `draft.roles`.
- A promised shrine blessing is carried by one thing: the source's Hist or shrine, a Hist placed by hand, else a young
  Hist the tools add in the town's middle; never a gland, a root or a dead twin. Where the Hist has quest states (a
  sick and a healed tree are two refs), name the one ref standing in every living state, the tap where its minder
  kneels, as `draft.shrine.ref` and run `draft stations`; the place map then shows one shrine. Look at it.
- The blessing is what the record's shrine-blessing give names (waterbreathing, resist poison, resist fire, fortify
  health and the rest, each for eight hours at vanilla's magnitude; "for an Argonian, ..." gives what follows to that
  race alone and what comes before to every other): the build reads the give's words (`build.blessing_effects`),
  and a give that names none blesses with Resist Disease. Word the give as the blessing it is.

## Things outdoors

- Nothing stands on its rim or hangs in the air: a disc, a shield or a dish stands against something or lies flat;
  a leaf grows from a stem; a cloth hangs from a bar and a line ends at a post.
- No mirrored pairs: two of one piece either side of a way read as made by a tool; vary the pieces or their turns.
- No even rows: plants, stakes and stacks set in a grid read as planted; scatter them as they would fall or grow.
- A boat lies at water, afloat or drawn up on the bank's edge, never on dry grass; only a boat on its building rack
  at a boat-wright's bench stands ashore, by the bench.
- A trough, a rack or a stack stands against a wall, never through it; a tree, palm or plant stands clear of every
  wall and rim by its trunk's width, read from the wall's real triangles, and one through a wall is moved clear.
- Every way in shows harmless life by day within Skyrim's median nearest critter to a village (20.5 m,
  `newworld/sources/ecology/skyrim_villages.json`), as Skyrim's villages do: the region's day kinds as the ecology
  binds them (`bindings.json` `critter_kinds`: bees for cicada-chorus, dragonflies for reed-borer, Skyrim's circling
  bird for crow or kingfisher), each placed by hand on dry open ground in a walker's view of the arrival, clear of the
  way and of what the place built (`look <place> place <base> x,y --above 60`, the bird `--above 900`). A place's
  night torchbugs do not count by day. Measure the nearest of each kind from `arrival.json` before and after.
- A porch or vestibule before a door is dressed as its maker dresses that entrance, read from the maker's own uses of
  it (every source bundle that places the piece): Black Marsh leaves its mud dwelling's entrance bare but for its
  door and, in some, a light. Nothing stands on the way from the porch's mouth to the door.
