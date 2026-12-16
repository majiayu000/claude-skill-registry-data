---
name: place-rooms
description: A place's interiors - the source's rooms carried with their door pairs and arrivals, a building's rooms added from one other source, a room made new from a kit when no held cell serves, inner and back doors, cuts and strips, locks, each household its own room (a different carried plan where many buildings share one, the rooms' use and furnishing per household, no two rooms near copies) and the name each room's door shows. Use when the baseline's rooms are carried, when several buildings share one source interior, when a story needs a room the source lacks, when a room keeps too much or too little, and when a room's name is wrong.
---

# Rooms

Step 5 of the place path ([place-system](../place-system/SKILL.md)). Stages: `add`, `names`. Every door of a room,
its leaf, frame, pair and arrival, is [place-doors](../place-doors/SKILL.md)'s.

## Carried rooms

`draft wholesale <place_id> --offset <u> --rooms` (`place-site`) gives every laid source door its room: the copy of
the source cell, the pair of doors, the way out landing where the source landed it. A cell several houses share is
the one room behind its way out, and a house given a room of its own keeps its source leaf, re-pointed to the new
room (place-doors); a room's inner doors are the source room's own leaves in their own frames, Nordic or not, never
swapped or stripped, and only the pairs and arrivals are ours; a cell whose ways out all serve one building is copied whole
(`--whole <room,...>`). A copied room keeps the source's lights and its source navmesh (a cut copy's cut to its box, each triangle by
its centre) when that is one island reaching every arrival and every piece of furniture; else the build meshes it
again and says why: set a cut copy's furniture on the source's own walked floor, never in a dead end its maker left
unmeshed. Every room takes
the location of the ground its way out opens onto (a room reached only from another room, that room's), as Skyrim's
rooms do: the map, the save list and an arrival trigger read it. The `doors` check fails a room left with none, which
means no door from the ground leads to it.

Strip what the record does not want from a room: the door's `room.drop` `{source ref id: why}` (a container of
levelled treasure, a king's guards, traps), `room.strip` `{base editor id: why}` (every piece of a base), Nordic
pieces judged as outside (`place-site`). Part of a large cell is copied by a cut, `room.cut` `{"box": [x1, y1, x2,
y2]}`; close every opening the cut leaves with the kit's own door or wall piece.

Every load door carried into a room leads somewhere: it is paired with a room of ours, or, where the room beyond it is
not carried, it is its maker's own non-load twin of the same look (the shut leaf the maker ships beside the load one,
`ImpDoorExtHoleDoor01` for `ImpDoorExtHoleDoorLoad01`), so the room shows a shut door. A load door with no pair
fails the plugin's parity check, and `restoredoor` refuses to put a load leaf back on a door with no room beyond.

## A building's rooms from one other source

A building's rooms and its door pairs come from a mod other than Black Marsh & Valenwood first where that mod uses
the same building; Black Marsh & Valenwood's own rooms only where no other mod uses it.

The building is placed by `place-adapt`. Its door row carries `room`: `copy_of` `<source_id>/<cell>`, `door` (the
cell's way out), `space` (our space id), `arrival` (in front of the door, on the walk it is reached by: `[x, y]` on the ground, `[x, y, z]` on a deck or a
ship), `drop`.
Where the door opens onto a porch, set the door `on` its building and the arrival at the porch's foot. Run
`python3 -m tools.places draft add <place_id>`: it copies the room, pairs the doors and removes every further way
out. A room's own inner door (a cellar off a hall) is kept by copying the cell whole.

## A room made new, or grown from a kit

Carry a room wherever a held cell serves the record as it is, or with a strip, a cut or its furnishing redone. Make
one new only when none does: a ruin, a cave run or a chamber the story needs whose plan no held cell has.

- **Made new**: the door row's `room` with `cut` `{"empty": true}` copies only the source cell's header (lighting
  template, sound, flags), none of its refs; `door` names the key of an added door row standing in the room
  (`space`, `pos`, `rot_z`, `base`, `arrival` [x, y, z] on its floor), and `draft add` pairs it with the outer door
  both ways. Every piece is laid by hand from the kit (`place-kit-rooms`).
- **Grown**: a cut copy keeping the source's entrance, extended by the kit's pieces (`place-kit-rooms`).

Either is then lit, named, furnished and looked at here like any other room; the build meshes its navmesh from the
pieces laid. A room added by hand (its `space.json` marked `added`, its `door_from` a row of the hand's, laid or still
to come) is no stage's to take out or rewrite; after `draft wholesale --rooms`, which lays every room again, check it
is still there with its door pair.

## A room inside another, a back door

- A room behind a door inside another (a strongroom off a hall) is a `draft.add` door standing in that room,
  `space` set, with `room` and an `arrival` [x, y, z] on the room's floor.
- A further way in is a pair of added doors: one in the room, one outside naming it in `pair`, each with `arrival`.
- Put every inner door on a wall whose floor the source's navmesh covers.
- A room below a floor (a cellar, a hideout under a cave) is entered as Skyrim enters one (`docs/design/blocks.md`, A
  room below a hatch): Black Marsh North's pair, a `FarmBTrapdoor02` lying on clear floor above, and inside a
  `FarmBTrapdoor01` standing on the room's floor where the ceiling stands 232 over it (find the spot by casting the
  floor and ceiling over the room), so its trapdoor is in reach from the ladder's foot; the two paired both ways,
  each `arrival` set by [place-doors](../place-doors/SKILL.md) (The arrival); no door stands in the room's wall (a carried room's
  way-in door and frame are taken out and the wall left whole). The studio may draw a trapdoor's mesh lying flat
  where the game stands it on edge: the door check reads each trapdoor we place by the game's own bounds, and fails
  one on edge or with its top under the floor at its spot.
- Rooms are kept as Skyrim keeps its towns' (`docs/research/skyrim/routines-and-locks.md`), by the build from who
  lives and works in each: a home is owned by its household and private, its way-in door (the door out to the street, or
  for a room entered from inside another, as a home below a market's hatch, the door back to that room) locked on the inner side by
  the household's richest member (W1 and W2 Novice, W3 Apprentice, W4 Adept, W5 Expert); a shop is built as
  `place-npcs`, A service-giver, step by step, says; an inn, a spell-trader's hall and a room only guards live in are public
  and open, but a spell-trader who works in their own household's home keeps it a private home; every member or
  worker carries the room's key. A private home with people also gets a Lock List (its household) and its way-in
  doors owned by the household: a member's eat or home package unlocks the door when he arrives, and it locks again
  when the last one on the list leaves or goes to bed; entering then is trespass. Every lived-in home is locked so: a
  home with no lock is never opened by its list, and entering it is trespass at any hour.
  A public room has no list. A room nobody lives or works in is left as the source has it, a lock on it a lock only.
- A door's own lock is its row's `lock` ({level, key, flags}) and a room's own owner its space's `owner`: either one
  set by hand stands over the rule. A container's key keeper is a stock row (`place-stock`).

## Each household its own room

A carried room is the source's, made for the source's people; ours live there now, and the place's people source and its
record's `idea` say who they are. No two rooms of a place, and
no room and the source's own, are left near copies: `python -m tools.places interiors <place> alike [--with
<place> ...]` names every pair that holds nearly the same things on nearly the same spots: half or more of their
furnishing by base (0.5) and three tenths or more of the furniture on the same spots from the way in (0.3). Each
named pair is redone until it passes. Skyrim reuses one floor plan for up to about three buildings of a town and never their
furnishing (Windhelm's Argonian Assemblage, warehouse and Shatter-Shield office: one shell, at most a tenth of the
furniture on the same spots).

1. **The plan.** Every Argonian home takes its plan from the Argonian room kit
   (`newworld/sources/rooms/argonian-kit.json`): a held interior shell (King of the Murkmire's, Curse of Cipactli's
   and Argonian Lake House's mud huts, pods, round huts, houses and manor, each paired with the exterior it was made
   for), carried as one unit with the floor pieces and fixed stairs its source cell lays in it (its `with`), its
   floor height and walkable outline measured from the unit's real triangles, never its bounds; and one of the
   shell's layouts, laid inside that outline at that height, the kit's partitions, floors, stairs and door frames set on its 64-unit grid
   to divide it (open; sleep and hearth; sleep, hearth and store or work). No two buildings of a place take the same
   shell and layout, and one shell serves at most three buildings of a place, as Skyrim's towns reuse a plan; across
   a region a shell and layout is used again only turned or with another use of its rooms (step 2). Choose the shell
   that fits the building outside, its footprint and door side judged from the real meshes of both (`look at
   <building>`, `section`, `in <room> overview`); where the building's own source cell is one of the kit's shells it
   keeps it, with a layout of its own. The shell is carried by `draft add` with its door pair (above) as an empty copy
   of a cell built on it (`cut` `{"empty": true}`, its light and sound kept), and its layout's pieces laid by hand
   as rows of `draft.add` (`place-kit-rooms`, Lay the pieces by hand: on the grid, every opening a doorway a person
   walks through, `kit walk` one island). A building no shell fits is named to the lead as a made shell owed. A
   non-Argonian building (an Imperial fort, a Dunmer tower, a ship) takes a carried room of its own people. Choose before furnishing,
   one home for each household by who lives there (trade, wealth, size) and the building outside, the reason written
   in the place's notes. Read every candidate's surfaces first: `python -m tools.places interiors <place> surfaces
   --plan <source_id>/<cell> ... [--planes]` gives each plan's share of stone and of plain glaze (the ceramic
   plaster, one flat colour) from its real triangles, and with `--planes` every glazed wall plane. A stone shell
   is no Argonian home (only the Xanmeer is stone); prefer the plan with no glaze, and a glazed plan once carried
   has every glazed field faced (`place-dressing`, Walls of one colour), its planes read from `surfaces --space
   <room> --planes`; `python -m tools.places rehouse <place> <space> <source_id>/<cell> --why "<why>"` carries the
   choice out (the room keeps its space, name and door; its household is put in the new room's beds; `--refit` takes
   an agent's own furnishing out with the old plan, never an owner's; a room added by hand is re-housed behind its door outside, once that door is laid; every other room's files and every row outside stay exactly as they were). A room a quest stands in keeps its plan. Choose a
   home that sleeps the whole household (its beds, doubles for two, and floor for a mat); a household moves whole and
   only by `rehouse`: no stage moves who lives where, and the streets stage refuses a run that would. `rehouse`
   seats the room's doors again in the plan they now stand in, each at its maker's sitting, and names any door no
   maker's pair decides ([place-doors](../place-doors/SKILL.md)).
   Small houses share a few shells and differ by household, as Whiterun's do: the first room of a shell is made
   whole as a block (the shell, its layout, its light, its door pair and arrival, furnished and looked at in the
   game), and what the proven empty shell is gets written in the place's notes; only then is it copied. Run
   `interiors <place> alike` after the third copy of a shell, not at the end.
2. **The use.** Within a kept plan, give each household its own use of the rooms from who lives there
   (`place-people`: trade, wealth band, household size, culture): which part sleeps, which cooks, which stores,
   which is the workplace. A smith's house keeps tongs and a quench by the hearth and sleeps in the back; a trader's
   holds her stock nearest the door; a large household sleeps three to a room on mats; a poor one cooks where it
   sleeps.
3. **The furnishing.** Then furnish it by hand, inside the room, looking: `place-dressing`, Furnishing a room.

The shell stays as carried: its walls, doors and arrivals, its floor (the navmesh rests on it) and every ref a
person, a quest or a promise names (a swapped piece keeps its id; a moved one is re-pointed). A room that cannot be made to fit its
household within its shell takes another carried room by step 1.

## Fitting the building outside

A room fits the building it is behind, judged early, once its shell is chosen and before anything is furnished:

- **Made of what the outside is made of.** A cracked-mud house opens on mud walls, a plank hall on planks, a reed
  hut on reed: the shell is chosen for its material as much as its plan, and a shell of another material is never
  carried behind a door. A furnished timber hall already carried behind a mud door is faced inside, wall by wall,
  with the mud facings (`ArgoniaOwn.esp:000A29`, `000A2A`: King of the Murkmire's plank wall panels in the towers'
  cracked mud, timber battens kept), swapped for its plank facings by `swap`; its posts, beams and vault stay timber,
  as the towers' trim rings are.
- **Windows agree.** Outside and room agree wall by wall: a window seen outside is a window in the room's matching
  wall, and a room's window is a lit pane in its wall, never the sky let in. A room with no window outside has none
  inside and is lit by its fixtures.
- **The room's light.** A room keeps its source cell's lighting unless its `space.json` sets `"light"`: a lighting
  template's form key (the cell takes every field from it), or an object with `"template"` and any of `"ambient"` and
  `"directional"` (`[r, g, b]`) and `"directional_fade"` (0 to 1) written on the cell itself. A room whose source
  throws a hard directional light and sharp shadows is softened with a dim directional (about `[40, 36, 30]`) and a
  low `"directional_fade"` (about 0.2), its warmth left to its fixtures.
- **Shape and size.** The room is the size the outside promises; its footprint follows the building's (a small square house never opens on a star of halls).
  Skyrim's rooms run 0.9 to 1.6 times their building's width (a farmhouse or inn 0.89 to 1.42, a city house up to
  2.26 in Riften; `docs/research/skyrim/interior-to-exterior-size.md`): a room more than 2.3 times its building's
  width, or with more storeys than the building shows, takes another plan; it is larger only where the building
  gives the room, as Markarth's rooms cut into the rock behind a facade: a house built into a bank or a cliff, a
  cellar under it, a hut whose stilts stand over a deck below. Compare the two from real meshes: `look <place> at
  <building>` and `section` outside, `in <room> overview` inside, the room's plan against the building's. A cave or a
  ruin under a mound is compared with the relief over it.
- **Floors.** A two-storey building has its upper room above the ground floor and its cellar below, joined by
  stairs or a ladder laid without a gap, never by a trapdoor where the source has a stair.
- **The door and the arrival.** The room's way in stands on the side of the room that matches the building's door
  outside; its arrivals both ways are [place-doors](../place-doors/SKILL.md)'s (The arrival). A room's north marker, where its source has one, turns its
  local map to match (the build carries it); a room added from another source or grown from a kit has one, turned
  so the map's north is the world's.
- **Doors.** Both ends of every pair, the street's leaf and the room's, follow [place-doors](../place-doors/SKILL.md):
  the room's own door in its own frame at its maker's sitting, re-pointed and never replaced.
- **Nothing of outside shows.** No piece of the exterior, the void or another cell shows from inside: through a gap
  beside a door, between wall planks, past a cut edge. Each such gap is closed with the shell's own piece.

A room that cannot be made to fit takes another carried room (Each household its own room, step 1).

## Cell settings

A room is a cell, and its cell carries settings the player feels at once:

- **Light.** The cell's lighting template and its own ambient, directional light and fog. A carried room keeps its
  source's (the build copies the cell), but never the sky: the build clears ShowSky, UseSkyLighting and the sky
  region of every room, since a carried hut's thatch and gaps let the sun and a sky hole in, unless its `space.json` says
  `"sky": true` (a roofless ruin, as the Labyrinthian maze). A room added from another source keeps its own source's. A room grown new,
  and a carried room whose source names no template (its ambient then falls back to the cell's own fields, often a
  placeholder white that reads in the game as a blown-out room), takes the template of a room of the same kind and
  light from what we hold (a lit house, a dark cave, a lived-in cave where people trade as the Ragged Flagon's
  `Skyrim.esm:05C734`, a ruin) in its `space.json` `"light"`, never none and never one colour for ambient and fog alike: Skyrim's own interiors use one house template
  for most homes and a cave or a ruin template for dungeons, with directional light low (median 80 of 255 in the
  63 vanilla interiors we hold) so the room's own lights do the work. A room's daylight has a cause the player sees (a
  window, a door left open); a room with no window takes no sun streak and no leaf shadow: its template's directional light is low and casts no pattern, and every light has its fixture in
  view (`place-light`, Lights). Judged in the studio's night view, and in the game on the walk (`place-walk`).
- **Private or public.** A home or a shop is private (sleeping in its beds or staying after hours is a crime); an
  inn, a guard room or a temple is public: set by the build from who lives there (A room inside another, a back door, above), a
  space's own `public` standing over it.
- **Music.** A room plays its place's own piece, and a room copied from a dungeon cell plays the world's dungeon
  type. A hall-class room (the seat where the place's rulers or elders sit, as Skyrim gives its jarls' halls their own
  music) plays the place's hall music: its `space.json` says `"music": "hall"`, and the music itself is made at the
  draft by the skill `hall-music` (the promise list carries it while it is owed). A room whose use differs from its
  source cell's otherwise (a temple made from a dungeon, a dark cellar made from a house) says it the same way:
  `"music": "place"` or `"music": "dungeon"`.
- **Water.** A flooded room or a grotto has the cell's water at the height of the water outside against its door;
  a room with no water has none.
- **How much.** A room holds what it needs and no more: nine in ten of Skyrim's interiors hold under about 1,000
  references (median about 230). `interiors <place> check` says `over_refs` above that; a great room over it is
  thinned or split into two cells at a door.

## Look inside

Every room is looked at before hand-over (`place-look`, Inside a room): `look <place> in <room> overview`, its
arrival still `look <place> in <room> overview --arrival door` (or `--arrival <door id>` for another way in: stood
on the arrival's point and heading, the eye 135 over the feet and pitched 8 degrees down, as a player first sees
the room; every room's arrival is taken this one way), `probe
--all` (an opening onto the void is closed with the kit's own piece), `interiors <place> check --space <room>`
(its `outside` lists a thing laid past the room's own walls and floors, in the void), `playwalk --rooms`.

## Room names

The tools name each room (`docs/design/place-studio.md`, Room names): the promise kept in it, else its household's
head ("Ixtul-Bei's House"), else the source's name unless it is a builder's leftover. A room nothing names is your
call in `draft.room_names` `{space: {name, why}}`, named for what a player finds inside. Run `draft names
<place_id>` after any change to who lives or works where.

The name a door out of a room shows is [place-doors](../place-doors/SKILL.md)'s (The pair, the arrival, the name,
the lock).

Enforced by the checks: every room named, no leftover name, no two alike (`draft check`); doors paired and rooms
reached (the build's `doors` check); a copy holds to the source room it keeps (`rooms`).
