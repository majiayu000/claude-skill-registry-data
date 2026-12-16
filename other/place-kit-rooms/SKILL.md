---
name: place-kit-rooms
description: Build a room from a modular kit - a ruin, cave run or dungeon made wholly new from the kit's pieces in an empty copy of a source cell (its lighting, sound and flags kept), or a copied cell's entrance grown by the kit's halls, chambers and dead ends - measured from the pieces' geometry, laid by hand in the studio scene so every opening meets another or is closed, then entered by an added door, lit with fixtures, meshed for walking, furnished and looked at from inside each room. Use when a place or a quest needs a ruin, a cave run or a dungeon chamber that no source cell holds as it is, or a carried room must grow by a hall or a chamber.
---

# Rooms built from a kit

A room is carried from a source wherever one serves (`place-rooms`). Where none holds what the place needs, the
room is built from the kit of the culture the record names, by hand and by eye: the agent chooses each piece, sets
it, looks; the kit tool measures and checks openings, it never designs the room.

## Made new, or grown

- **Made new** (the usual case): an empty copy of a source cell of the same kit, `room.cut` `{"empty": true}`. It
  keeps the cell's header (its lighting template and colours, fog, sound, flags) and none of its refs; every piece,
  the way in among them, is ours. Use it whenever the room's plan is ours to choose, and always where no cell of
  the kit has an entrance that serves.
- **Grown**: a copied cell cut to the part that serves, `room.cut` `{"box": [x1, y1, x2, y2]}`, its way out a load
  door inside the box, extended by the kit's pieces. Use it only where the source's own entrance or chamber is what
  the record wants and only a hall or a chamber is missing.

## Choose the kit and the header cell

- The kit of the culture the record names, from the mods we hold; the Nordic one never for an Argonian space. A
  marsh ruin uses the Ayleid kit King of the Murkmire places (`AYLDInt...` statics: small halls `AYLDIntSmHall...`,
  large halls `AYLDIntLrgHall...`, the narrow-to-wide `...TransNarrow...`, `...DeadEnd...`, `...CatacombWall...`,
  `...GateFrame...`; its mossy and wet-stone variants `...WS`, `...Moss` for a sunken marsh ruin). A cave uses the
  cave pieces of a held cave cell; a xanmeer interior the xanmeer pieces.
- The header cell is an interior of the same mod built from that kit, lit as the room should be (its `light` in
  `out/places/bundles/src.<source>/spaces/<cell>/space.json`): `LoreisianInt01` for a King of the Murkmire ruin.
- One kit per room; two kits of one family meet at the kit's own glue piece (a `TransNarrow` between small and
  large halls).

## Measure the pieces

`python3 -m tools.places.kit <mesh>... [--json] [--corner x,y --heading deg]` reads each piece's rendered geometry:
its **openings** (the sides a neighbour continues, the plane each lies on, span and floor), the **cells** it
covers, its **pivot** (the mesh origin from its first cell's corner) and the grid's **phase**. Measure every piece
you will use; never assume a module. Skyrim's Imperial halls sit on a 128 grid, pivots centred; the Ayleid large
halls on a 512 module with a phase of 64 (`AYLDIntLrgHall01`: pivot [192, 256], openings at -192 and +320; the
four-way, corners and gate frame centred, openings at plus and minus 256).

**A kit that does not snap on a grid.** A piece whose openings disagree with the module (a half-module hall, a door
frame 5 units deep) sits on the kit's fine step (16 units) instead: place it by its measured opening planes, not by
cells. A cave kit with no straight openings (organic walls) is joined as Bethesda joins it: overlap the two pieces
by their mouths, look from both sides at eye height (`in <room> at <piece> --eye`), and close any light gap with the
kit's own rock or cap piece; `probe --all` is the check, not `unjoined`. Never hide a seam with a prop.

## Lay the pieces by hand

1. Sketch the room's plan in rooms a player reads: a way in, a crossing, chambers off it, each with its purpose from
   the record (a burial room, a shrine, a store). Three or four rooms make a small ruin. Make the rooms differ in
   shape and in height, never a row of like boxes: a burial room down a stair (`...LrgHallStairs01` drops 320), a
   shrine up one, a narrow passage opening into a wide crossing.
2. Start at the way in. For each piece choose a heading of 0, 90, 180 or 270 (clockwise from above,
   `docs/design/place-studio.md`, rotations: at 90 a `+Y` opening faces `+X`) and the position that puts its opening
   on its neighbour's plane: `kit.placed_at(piece, [x, y, z], heading)` gives every opening's world side, plane, span
   and floor.
3. Check the whole lay before writing it: `kit.unjoined(pieces)` lists every opening no other piece meets (opposite
   side, same plane, overlapping span, same floor). Close every open side with the kit's dead end, cap or door frame;
   the lay is done when it lists nothing.
4. Check it is sealed, once written: `python -m tools.places.kit leaks <place> <room>` casts rays from every floor
   point a player stands at and names each that sees the void (a piece open at its side, a hall lacking its cap, a
   stair without its walls; `kit.leaks(tris, points)` for a lay not yet written). A piece that leaks is closed with
   the kit's own wall or cap, or swapped for one that is whole; the room is sealed when it says so.
5. Write each piece as a row of `draft.add` in the room (`space`, `pos` [x, y, z], `rot_z` in radians, `base` the
   kit static, `kind` static, `why` naming what the piece is in the room's plan) and run `python3 -m tools.places
   draft add <place_id>`; or set it by hand in the scene, `look <place> in <room> place <base> <x,y,z> --rot <deg>
   --why "<why>"` (`place-look`), and `look commit`.
6. Look after every few pieces (below), empty, from each room's doorway: a piece that reads wrong is moved, turned
   or swapped, by hand, before anything is furnished.

## Kit craft

- Every shell piece stays on the kit's grid and square to it: positions on the module (or its fine step where the
  kit needs it, never finer), headings in right angles (or the half of one its corner pieces use), level. A piece nudged goes back on the
  grid with what stands on it. `interiors <place> check` names a shell piece turned or tilted off the grid.
- A kit piece is used as what it is: never a pile of rocks for a stair, a floor piece stood up as a wall, or a
  chair bled through a wall to make a shelf. A shape the kit lacks is taken from a kit that has it, met at a glue
  piece, or named to the lead as a gap.
- One culture's kit and one wealth's furniture in a room (`place-dressing`, Furnishing a room); a second kit only
  where the place's story joins two (a cave dug into a ruin), at a doorway or a glue piece.
- No surface shows an open field of one plain colour, of any colour, a backing seen through a gap included: a kit
  with glazed or plastered panels has each faced as the place's builders would (planks, reed or mat panels, hides,
  shelves). A wall piece that draws one face only is found from both sides (`in <room> at <piece> --eye` from inside
  and from behind) and backed with the kit's own piece where the player can see its empty side.
- Statics and rocks may be scaled within reason; a kit shell piece keeps the kit's scale, so its openings meet.
- A room is as large as the ground outside can hold it: a cave into a hill or a ruin under a mound is laid over the
  exterior's own relief (`place-rooms`, Fitting the building outside), deeper where the hill rises, before anything
  is furnished.

## Caves

- Cave walls are solid rock (only a mud or sand cave's floor gives): loose things stand on the rock, never in it.
  Beams, ramps, platforms and posts are structure and go into the rock at their ends, as a builder would set them;
  the boards of a platform barely, so the rock still reads as solid over them. A ramp or a dock's boards are seldom
  level: what stands on them is tilted to them.
- Rocks of the cave's own set add detail, never the exterior's rocks; the cave wall stays visible between them,
  at the density of the source's own caves of that set (compare one in `look --source <source> in <cave>
  overview`).
- The way in from the world is a doorless mouth where the source has one (the kit's black-door load piece), with
  a passage on to the next cave cell the same way.
- Size by chambers: a small cave holds one to four chambers between its halls, a medium three to seven, a large six
  or more, each in one cell; only a huge cave, or a part that needs water when the rest does not, takes a second
  cell. A mine's dig is a large chamber where it fits.

## Ruins and tombs

- A tomb or barrow descends from its way in (a stair down at the entrance) and keeps working downwards; a medium or
  large one ends in its great chamber.
- A tomb holds the dead and their offerings: urns on its altars, banners of its own people rather than tapestries,
  no rugs, shelves, crates, barrels or planters except where a story places them.
- A haunted room carries its sound (the source's acoustic space and sound markers, kept by the copy).

## Wrecks and flooded rooms

- A wreck holds no tapestries or rugs, and its shelves are not tidy: plates and bottles fallen and scattered.
  Only what a script holds afloat floats; everything else lies where it fell, on the hull's real surfaces.
- A flooded room's water height is the cell's (`place-rooms`, Cell settings), set to the same height against its
  door as the water outside; plants that grow to the surface break it, those that grow under it stay under.
- Bulk goods on a ship are secured: on shelves along the hull's posts, never loose stacks on the deck; a ship at
  sea creaks (its sound marker).
- A room laid at a tilt to match a wreck outside is tilted last, after it is furnished and its mesh walked.

## Make it a room

- **The way in** of a room made new is an added door standing in it: a `draft.add` door row in the room (`space`,
  `pos`, `rot_z`, `base` the kit's own door, `arrival` [x, y, z] on the floor in front of it) whose `key` the outer
  door's `room.door` names. `draft add` pairs the two both ways (persistent, each landing at the other's arrival).
  Set the inner door where the kit's own cells set theirs, its leaf in the kit's own frame or entrance piece
  (King of the Murkmire's Ayleid door `AYLDLDoor02` at the top of `AYLDIntSmHallStairsEntrance01`, 208 units behind
  its origin and 268 up, turned to face down the stair), exactly as the kit's cells pair them
  ([place-doors](../place-doors/SKILL.md)).
- **Light**: the kit's own fixtures with their lights (`place-dressing`: welkynd clusters `AYLDIntWelkyndClusterFX01`
  with the blue light Skyrim pairs with them, candle plates), set by hand in each room where its people would have
  set them (at the walls, by the dead, before the altar); the `lights` stage gives each its paired light, and the
  header's lighting template does the rest.
- **The name** its door shows: `draft.room_names` (`place-rooms`, Room names), for what a player finds inside.
- **The navmesh**: a cut copy walks on its source's own mesh cut to its box where that is one island over every
  arrival and piece of furniture (`place-rooms`); otherwise, and in a room made new, the build meshes the room from our pieces' collision, and in a room made new walks
  each stair as a ramp over its treads (the Ayleid stairs' risers stand over the agent's climb, as Bethesda's own
  hand-laid stair meshes run as ramps) and keeps only the mesh its way in reaches; it says so in its notes
  ("generated (N triangles)"). Before any build,
  `python -m tools.places.kit walk <place> <room> -- x,y,z ...` meshes the room the same way and says whether one
  island holds every point given (the way in's arrival and a point in each room of the plan). Furnishing that
  splits it is moved or swapped for a smaller piece; a room is built only when it says "walkable end to end".
- **Furnishing** for its purpose, by hand inside each room (`place-dressing`, Furnishing a room): urns and
  sarcophagi in a burial room, an altar and offerings in a shrine; and along the passages what the ruin holds (the
  kit's fallen stone, tiles and silt, its mossy rubble in a sunken one, a dragged-out jar), enough that no stretch
  of a walk is bare wall and floor, and no more. Choose interior pieces by their size (the catalogue's `bounds`):
  the exterior heaps (`AYLDRubble0N`, `...Moss`) and tile piles are hundreds of units across and fill a hall.
  Set each on the floor the piece gives there (`kit.floor_points`); a kit hall's floor is not always its openings'
  floor. Break any symmetry a fall would not make.
- People, things and quest spots follow the usual steps.

## Look inside each room

`look <place> in <room> overview` (from above and from the way in), `in <room> walk door <far piece>` (a frame at
each station, on the room's floor, the last a pace short of its end), `in <room> at <piece> --stand x,y` from each
room's doorway and from its far end looking back (the eye stands at a person's height over the floor there), each
still in the room's own light (the welkynd and candle light as the player sees it, never brighter: a room too
dark to read its shape and its way on takes more of the kit's fixtures by hand); an eye in a room that sees the void
fails its capture, so move it or close the hole, `in <room> probe --all` (nothing
floating), `interiors <place> check --space <room>` (floaters, bleeders, lone things; a kit hall is measured by its
real walls and floor), and after a build `playwalk --rooms` (the room walk reaches every room). Look at every
capture and judge it: a joint that shows a seam, a step or a gap is moved onto the grid; a frame that shows the void
is a leak to close.

Checked by: `kit.unjoined` (nothing open), `kit leaks` (sealed), `kit walk` (one island before a build), `probe
--all` (holes, floating pieces), `interiors <place> check` (shell pieces off the grid, floaters, bleeders), the
build's `doors` (paired both ways, each arrival on the mesh), `rooms` (an empty copy holds none of its source's refs)
and `navmesh` checks, `playwalk --rooms`.
