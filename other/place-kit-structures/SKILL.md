---
name: place-kit-structures
description: Build an outdoor structure by hand from a modular stone kit we own - a raised plaza, a terrace wall with its stairs, a shrine platform, a quay edge, a Mesoamerican stone house - measured from the pieces' real triangles, laid piece by piece in the studio scene so every finished face looks out and every open back is hidden, dressed with the kit's mossy variants and the maker's own plants, and looked at from far, near and eye height. Use when a place's design or adaptation adds a stone structure that no source holds whole.
---

# Structures built from a kit

A structure is carried from a source wherever one holds it (`place-source`, `place-adapt`). Where none does, and a
held kit has the pieces, it is built here by hand: the agent chooses each piece, sets it and looks. This skill owns
the stone outside and the growth on it. It passes on:
- rooms inside a kit: `place-kit-rooms`; a house built here needs a room behind its door, made there;
- the door of a stone building, and its pair into the room: `place-doors`;
- the open ground beyond the structure's feet (paths, stations, sap pools): `place-grounds`;
- moving, sinking, probing and the cold look: `place-look`.

## 1. The kit and its measures

The kits we own for Argonian stone are tabled in [reference.md](reference.md): each piece's size, its origin, its
level tops, which sides are finished and which are open backs, collision, scale the maker used, and the maker's
dressing palette. Measure any piece not in the table before using it:

    python3 -m tools.places.kit faces <mesh path>...

It reads the real triangles: size, origin (`lo`, `hi`), each level top's height (where the next piece or a person
stands), each side seen from outside as `finished`, `back` (an open back: the game draws nothing from that side) or a
miss, and collision. Find the mesh by `edid` in `out/places/catalogue/bases.jsonl`; place by the form key.

Rules the measures give:
- A piece with an open back is used only with that side against earth, a floor or another piece. The outer set's
  wall `XanmeerExtWall01` is finished on its `-X` face only and open on top: it is a retaining face, always capped
  by `XanmeerExteriorFloor` at its top (z 256).
- The second set's walls (`XanmeerNewSet02Wall...`) are finished both sides: the walls of a free-standing building.
- A piece's name is not its shape: the second set's `Wall06` (mesh `..._open_...`) is a closed panel. Use a wall as
  an opening only when its measure lets rays pass through the face (`miss` on `+Y`/`-Y` of four in ten or more:
  `XanmeerNewSet02WallOpen03`, the wall's own height, 266 wide).
- A piece with no collision (Cipactli's `1mjyaztecbuilding...`) is never walked on: use King of the Murkmire's copy.
- A scale is taken from how the maker scaled the piece (reference.md, "maker's scales"), or to meet a measured top:
  a flight is scaled so its top meets the course it climbs (`XanmeerExtStairs01` at 256/333 = 0.77 for one course).

## 2. The plan

Before placing anything write the plan on the kit's module (256 units, 3.66 m): the footprint in modules, each
level's height in courses, which face of each wall looks out, where the flights climb, where a person walks, and for
a house the door's wall. Size against a person (128 units).

A house here is Mesoamerican stone throughout, in the kit's own language: no thatch, no timber roof, no piece of
another culture. It is the Maya range house: a long, low block on a stepped base with a flat top, and a way in
that a player can see is one. Its parts, from the ground up (offsets and scales in reference.md, "House pieces"):
- the base: courses of `XanmeerPedestal01` at 0.75 (194 square on a 194 pitch, 24 a course), four tiers, each tier a
  whole grid one pedestal wider and deeper than the one on it, so every side is a flight of broad treads and no
  separate stair is needed; the lowest tier sunk 8 under the lowest ground of its footprint; the top tier's measured
  tops are the deck. No apron of `Mantle01` (its rough runs ride over one another) and no paper-thin tile cap (two
  paving patterns overlap, and a tile edge seen from the side is a wire);
- the door: the maker's panel `XanmeerLDoor01` (4.2 m), whose arch is set in its own wall face, with its two pillars
  (`place-doors`); `XanmeerLDoor03` leaves its arch arms ending in raw cuts above it and is not used on a house;
- the block: one `XanmeerExtWallPiece02`, its scale measured from the door: (door panel's top + 60 - (deck - 6)) / 235,
  so a band of wall stands over the door's head; no medial moulding (`Mantle01` runs read as planks piled at different
  heights, and over the door they cut the arch);
- the upper zone: three by three `XanmeerExtWallPiece02` at 0.45 x (block scale / 1.35), sunk 14 into the block's top
  (its crenellated rim lets light through under a course set on it); its own top is the roof.
Several houses stand round a paved court on one shared platform at different heights: one on a terrace a metre up
(its own capped platform on the court, with two courses of steps), one on a one-course plinth of pedestals, one on
the court. King of the Murkmire's copy of Cipactli's small building `XanmeerExtStructure07` (a columned pavilion
with a 3.2 m ceiling, too low for the door group) becomes a house when closed by a back wall, end walls and an inner
front wall of `XanmeerExtWallPiece01` at 0.93 with two open doorways under `Mantle02` lintels into its hall
(reference.md, "Ready buildings"). A carved frieze panel, a thin roof slab and a house-sized door are not in the
kit (reference.md, "Missing shapes"): a house is designed without them, never shown with a stand-in.

## 3. Choose the site and its stage

Every still of a structure is shot on a clean stage: `look <place> at ... --stage R`, R a little over the camera's
distance from the structure's middle (1400 for a house). The stage leaves out every placed piece past R of the subject's
middle (the world's giant trees reach limbs kilometres from their trunks, and those limbs hang in the sky of a still)
and the world's own small plants and ground cover (some draw as black specks), so only the structure and what was
planted for it show. Before building, take an empty-site still on the stage and have it read: nothing in it but
ground and sky.

Build on open ground that falls by less than half a course under the footprint: probe the corners and the middle
(`look <place> probe x,y`, ground at `box[0][2]`) and set the structure's base 16 units below the lowest. Where no spot
in the area falls less than that, take the least-falling one and bury the high side, or step the structure down the
fall by courses. A terrace goes into a slope that rises behind it, so its open backs sit in the earth. A quay stands
at a real shore: its finished face in water (ground under 0), its deck level with the bank top behind it.

Before building, list the world's tall things within 25 m of the footprint (trees, boulders, stumps: the place's
ground bundle refs taller than 4 m) and move the site until none stands in the footprint or between it and the
cameras of section 6; they cannot be deleted from a scratch session, and a still through a canopy or past a boulder
is useless. Leave one or two farther off to frame it.

## 4. Lay it by hand

1. Pick one origin and heading; place each piece in that frame:
   `look <place> place <form key> <x,y,z> --rot <deg> --why "<what it is in the plan>"`. `--rot` turns clockwise
   from above; a piece's `-X` side faces west at 0, north at 90, east at 180, south at 270. Form keys, origins and
   the placing offsets of corners, flights and busts are in reference.md. Plants and loose things go on the
   ground with `--above 0` and no z. Keep the ids of every
   piece you place in a file as you go: a group subject (`id+id+...`) is how you look at the structure, and the
   only way to take it back out.
   After each stroke, probe one piece of each base it added: a base given by a wrong key places a ref with no
   model (`edid` null), and whatever was to stand on it floats.
2. Order: the ground course, then each level's floor on the top the measure gives, then flights, then the crown
   (obelisk, bust, braziers), then the upper zone and roof.
3. Ends and corners: a wall end never shows. A house of solid blocks has none; a platform's or terrace's corners
   are `XanmeerExtWallCor`. After the walls, take a near still of each corner: a black hole at a join means a piece
   is off its point.
4. Steps and platforms, solid to the ground. A house stands on the stepped base of section 2. Any other stair is the kit's own flight (`XanmeerExtStairs01`, scaled to
   meet the course it climbs) or courses of `XanmeerPedestal01` at 0.95 (30.6 thick), one pedestal wide (side by side, their bevelled sides read as
   separate flights): n courses with one uniform rise no more than a course's thickness, the lowest sunk 8 under the
   lowest ground of its footprint, the top course's top the walking surface, its front 30 before the edge it climbs,
   each next course 42 further back and running back under the platform. A floor or paving slab is never a step. A platform is solid slabs on
   every side that can be seen, its walking surface the tile cap of section 2. Check each stair by
   `look <place> section` along it (each course's bottom on the top of the one below, the lowest under the ground)
   and by stills at standing eye height at its foot and from its side without grass (`--no-grass`).
5. A house's door is an owned door group set exactly as its maker set it (`place-doors`): King of the Murkmire's
   `XanmeerLDoor03` (4.2 m) with its two pillars at the offsets in reference.md, the slab's back on the wall face and
   the wall left whole behind it, on a house built tall enough for it; or a doorway with no leaf where the building
   was never made for a door. Never a door made up from pieces.
6. A hole in paving (round a tree) is lined with walls turned finished face in, so it reads as a well, not a pit.
7. After each course, take a still (section 6). Move, turn or swap what reads wrong before the next. `look <place>
   undo` takes back the session's last stroke, whatever structure it belonged to: build one structure at a time and
   undo only while it is the last one built. `look <place> move` carries every piece touching the one moved: to
   shift one piece, delete it and place it again.

## 5. Dress it

Every structure stands dressed in every round, so it looks grown into the marsh. Dress in this order, because a ray
or a plant laid first stops the next:

1. Growth on the stone, by `look <place> flush <base> <wall id> <heading> --height h`: `--height` counts from the
   wall's own floor (a retaining wall's floor is a course under its top: about 210 to 230 for a moss cluster under the
   cornice). Creepers (`DA13VineWall01` at 0.55, `WTIvyWall01`), moss clusters and hanging moss on some faces, never
   all; on a house hang growth on the lower wall below the moulding.
2. Ruins only: fallen mossy rubble of the same stone (`XanmeerRubblePile08Moss`, `XanmeerRubbleBlocks05Moss` and
   `06Moss`) at the wall feet and corners, sunk 12 units, never on a flight or a path; never a world boulder.
3. Clumps at the wall feet: three to six ferns and broad-leaved plants (sword and forest ferns, Cipactli jungle
   shrubs, swamp plants) in a clump at each corner, heavier at the back corners, lighter or none on the front; on a
   terrace's or plaza's decks a few in the corners against the next face. Vary kinds and scales (1.1 to 1.7) so no
   two clumps match and no wall foot is an even carpet.
4. Bigger growth behind and beside: a date palm, a tree fern or a swamp cypress framing it (palms 0.5 to 0.6,
   cypress 0.4), never in front of the face it is seen by; a tree stands on earth, never on paving.
5. On decks and tiers, plants and household things stand on the paving at its measured height (`place` with z = the
   walking surface + 1), never with `--above 0`, which seats them on the ground under the deck.
6. Bare trodden earth where people walk, painted (`look <place> paint ArgoniaNewWorld.esm:010039 --stroke ...`, size
   150 to 200) from each flight's or step's foot out along the way in, so grass stops at the path.

Mix the mossy and clean variants of a piece where both exist. A house shows that someone lives there: two or three
pots and baskets by its door and in its room (`place-dressing` owns the room). No piece flagged Nordic in
the bases (`TreeReachFern`, the farmhouse ivy, Windhelm's loose blocks).

## 6. Look, part by part, until nothing is wrong

Take a still after each course from one fixed three-quarter camera (`look <place> at <x,y,z> --stand <x,y,z> --plain
--clear`). Stills shown to people are lit `--clear` (a clear midday: blue sky, high sun), never stretched; it is the
studio's presentation light, and the game's light is judged in the game. The studio draws no shadows (its lighting,
"No shadows"), so a doorway recess shows as lit stone, not dark: say so beside the still, never darken it by hand.
Crop the studio's commit stamp (the bottom 48 pixels) before a still goes to anyone.

1. Overviews: far (15 to 25 m out and 10 m up, the whole structure and its framing), three-quarter (8 to 12 m), eye
   height on the path a person walks up (`--stand x,y` with no z puts the eye over the ground there), and the stair
   from its side without grass (`--no-grass`). A structure is never judged from overviews.
2. Close inspection of every part by its name, each a still at 2 to 4 m and one at eye height, enlarged and read tile
   by tile: each join line, each corner, each foot where stone meets ground, each stair tread and its sides, each
   doorway and its lintel seats, each roof edge and its underside, each floor. Where two pieces meet, a
   `look <place> section A B` across the join as well: the faces touch, neither passes through the other.
3. Every floor and deck: a low raking still along its surface, a top-down at 3 to 5 m, a section through two joins,
   and each slab's measured top (`look <place> probe <id>`, box top): all slabs of one floor share one top to the
   unit unless a step is meant, no two slabs share space (two faces in one plane flicker), no gap shows ground,
   edges sit on the grid of section 2.
4. Read each still cold (`place-look`, The cold look): a seam, two faces fighting, an open back, a black hole at a
   join, a piece floating or buried, a piece hanging past the edge it should sit within, scale against a person,
   growth hiding the face, dirt between a flight and the face it climbs. Anything floating in the sky is picked
   (`look <place> pick <still> px py`): if it is ours, fix it. If it is a world piece, take a still aimed at its
   position: the world's giant trees (scale up to 11) reach branches kilometres from their trunks, so a branch whose
   trunk stands outside the frame reads as floating. Frame the still so such a tree is wholly in or out; a world
   piece that floats in its own still is a fault of the ground, sent to `world-build`.
5. Fix each fault by rewriting the step of this skill that made it, rebuild that part, and take its stills again.
6. Done is an empty list, one structure at a time, smallest first: a fresh `inspector` with no brief but the kind of
   structure and the bar "faults a player walking past or up to it would see" reads every still and lists them;
   your own cold read agrees. Sort each row: stage or camera (cure once, in the stage or the shot), a piece seated
   wrong (cure by hand, by section and measurement), a shape the owned kit cannot make (redesign so the structure
   does not need it; record it in the missing-shapes list). Re-shoot only the stills whose rows changed. Keep the
   count per structure per round in the ledger; when it does not fall two rounds running, change the design, not its
   details. A structure whose list is empty is frozen and its stills filed; it is never shown with a fault.
7. A row that names the maker's own mesh (a ruin wall's jutting quoins, its mirrored block pattern, a door panel's
   rock infill) is cured by choosing another owned piece; when none serves, it is a missing shape, and the
   structure is not shown until the made kit holds it.

The film of a build is its per-course stills in order, crossfaded, each with a short plain caption of what that
course did, ending on the eye still.

## Where to build: the scratch session

A structure built to learn or to show is built in a scratch session of the proving ground (`look proving-ground
...`) on its open ground, and never committed: `look proving-ground reset` discards it. A structure for a real place
is built in that place's session and committed by `place-look`; it is an addition of the place's design
(`place-design`, `place-adapt`), and a house among them gets its room by `place-kit-rooms` before it is handed over.
