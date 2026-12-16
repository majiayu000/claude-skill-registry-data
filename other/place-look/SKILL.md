---
name: place-look
description: The drafter's eyes and hands in the studio's own 3D scene, outside and inside a room - probe for faults, section, at, orbit, walk and overview to judge, move, turn, sink, delete, duplicate, lay steps and set a piece flush into a wall, post or roof in a scratch session, compare fixes and commit the session into the place files as the agent's draft edits; and the hand-over look every place passes before the owner sees it. Use for any floating, buried or missing piece, any piece or structure to move, and before handing a place over.
---

# Look, probe and act

The inner loop of every step of the place path ([place-system](../place-system/SKILL.md)), and its hand-over look. The
tool is `python -m tools.places look <place> <verb> [args]`; its contract is `docs/design/agent-view.md`.

## Which verb

- **Measure for truth, look for judgement.** Whether a piece is held up, buried or floating is a number: `probe`.
  Whether a place reads well, a street is open or a group of huts looks right is a picture. A measure is in game
  units and is written down with its metres ([place-system](../place-system/SKILL.md), The working method).
- **Name what to look at; the tool places the camera**: a structure (`b04`), a piece id or its last characters, a
  door by its room, a person, a quest spot id, a unit (`house.SeekhatEldersHut`, `dock.03`), or `x,y`.
- **A source place by itself**: `look --source <source_id> <verb> [--ring <m>] [--centre x,y]` (overview, at, `in <room>` for any of its interiors,
  section, units), for choosing a source and its ground (`place-plan`, `place-site`); `look --source stop` ends its
  daemon.

## Reading a capture

Every view answers, per image, what it shows: `subject_seen` (the share of the subject's own pixels visible and in
the frame), `subject_fills` (its share of the frame), `occluders` (the three biggest things over the rest), and
`capture: good` or `failed` with `why`. A capture fails when under 35% of its subject is seen, the subject is small
while something else fills more, the camera stands on its subject, inside or under something, no ground is drawn,
one piece covers half the lens, or a near thing covers the lens; its image then carries the reason
in a red banner and `at` tries again by itself (other sides, further, higher, the canopy cut) until one is good, or
says no good capture is to be had and why. The banner is the tool's guess, never a
verdict: look at the picture and decide by eye whether it shows its subject well enough to judge, say so in a
line, and take another angle only when by your own eye it does not. A camera fault is never a fault of the place. A room is drawn in its cell's own
ambient and lights as the game mixes them (no shadows, no flicker), its walls with their relief, lit fires with a
simple flame and glazes with a sheen; a still shows each light's effect, never its mark (`--helpers` shows the
marks). Outside, the view is lit by day. How light or dark a room or a thing in it is gets judged in the game, never
from a studio still: the game draws rooms lighter than the studio does, so a still decides nothing about brightness,
and a doubt about it becomes a walk row with its stand. When something looks impossible, suspect the viewer first: read the
view's `census` and `drew`, and run `look truth`; run `look truth` whenever the look tool or the studio's drawing
code changes.

| Need | Verb |
|---|---|
| Every fault in the place | `probe --all` (floats, missing base, unresolved model, walkway end with nothing under it, door with no ground) |
| One piece's feet, rest and neighbours | `probe <thing>`; its `crosses` lists every crossing its real triangles are part of, either way round (it laid through a lit candle and its holder, or a jug laid through it): the same crossings `in <room> probe --all` lists with that piece for every piece of ours |
| Every leg of every structure on the ground, every door's sill clear of it | `python -m tools.places footing <place>` (the seating measure, `place-site`) |
| Where each stair, bridge and walkway end meets its deck or the ground | `python -m tools.places units <place> --joints`, then a `section` through each end it names |
| Heights at a glance; proof a piece is seated | `section <thing> --axis` or `section <x1,y1> <x2,y2>` |
| Judge a structure from every side at once | `survey <place> [<structure or unit> ...]`, `survey <place> --changed`, `survey <place> --all` (every unit in one call); a sheet that runs past its time budget fails the tiles it did not reach, said so: the sheet is the index; read each tile in `survey/<structure>/tiles/` (1280x960, listed with its score in `table.txt`) for detail |
| One more look at a structure | `at <thing> [--from n..nw] [--eye\|--high\|--top]` (1920x1440; `--grid` adds the ground grid, off by default), `orbit <thing>` (each panel its own file); `at <thing> --stand x,y[,z]` when the automatic camera lands in a roof: the eye over the deck under x,y, or at z when given (with `--eye`, z is the floor and the eye stands over it); a stand x,y inside a mesh (a stall, a crown, a shrub) or over nothing is moved to the nearest stand with the thing in view (as `stand` reads it), and the caption and the answer's `moved_stand` (from, to, why) say so; `--stand-report` refuses instead and names the free stand |
| A thing as a player walking the street sees it | `at <thing> --street D`: the stand on a path's centre line D metres from the thing, walked along the place's paths from its door (never straight through a field), eye at walking height, looking at it; of the streets at that distance, the one with the thing most in front of its door; the answer's `street` names the path, the metres walked and the other streets. `at <a> <b> ... --street D --sheet`: one contact sheet, each tile labelled with its thing and distance; a thing with no stand is listed under `missed` |
| Signs, trades and colours as by day | any verb with `--noon`: the stills outside lit at midday by the place's own weather (its day colours, the sun near overhead), not a flat fill; a room keeps its own light |
| The place's people where their day puts them | any verb with `--people`: each person a named stand-in at the stop their routine gives them; `--hour H` (0 to 24) draws them at H, else at nine |
| Where a person can stand to see a thing | `stand --for <ref id, unit, thing or x,y[,z]> [--from x,y[,z]]`: a point a person can walk to (the built walking mesh, any island, else the ground or a deck), stood off far enough to fit the thing in the frame (a building from 10 m at least, on its door's side; else on `--from`'s side), with the most of it in view by the real triangles (lines to points over its surface, met by the thing before any trunk, tree, deck or wall); printed as position, heading, pitch (up positive: a fire on a rock, a deck's underside) and the share in view, ready for the game walk's spots |
| The numbers of every house, deck, door, tree and loose piece | `measure` |
| See what stands under trees | any view with `--no-canopy` (from high or above it is cut by itself when the canopy hides most of the subject; the subject itself, a Hist looked at, keeps its crown, and a sap pool is never cut) |
| Is the way open | `walk <from> <to>` |
| A way in judged station by station | `strip <way id \| path id \| x,y[,z] x,y[,z] ...> [--stations 300,150,60,20,0] [--no-inside] [--no-grass]`: eye-height stills at each station out from the threshold (the line's end, or the way's in `approaches.json`), the threshold and the first view inside, each looking 40 m on along the way, with the grass the land grows and a legend of what is not drawn (light, weather, people); points with a height stand on that surface (a bridge's deck, from a navmesh); one sheet to read against the way's storyboard |
| A street or lane judged end to end | `along <path id or name \| x,y x,y ...> [--n 3]`: standing on it at eye height looking along it; a stop under a crown steps a pace on or back, then lowers the eye |
| The built town in a forest | any view with `--no-plants` (trees, plants and ground cover left out, as the studio's hide-plants switch); the hand-over looks with plants on, by day |
| A town's plan from above | `python -m tools.places planview <place> [--working]` (footprints, walks by level, porch fronts, ways in, squares) |
| How a player meets the place, walking it | `playwalk` (the tour), `playwalk <from> <to>`, `playwalk --rooms`; after every change to a stair, bridge, door or street, `playwalk` across it |
| Where to look next | `overview` |
| What is at a pixel | `pick <png> <px> <py>`: what is drawn there, then what lies behind it |
| A piece drawn black or plain | `look materials [<place>]`: every placed piece's shapes as the scene draws them (glass, effects, glow and alternate textures as the game does); each that would draw black or plain is listed with its cause (model unread, texture not held, no texture, a near-black opaque diffuse, an alternate texture not held, which keeps the model's own, a skinned shape drawn in its bind pose rather than hung by its bones as the game rests it: its lean in a still is not the game's); a texture on the wrong shape of a carried piece is a moved swap: `place-site` (Lay the baseline, step 6) |
| A thing the game draws that a still shows as nothing | `look undrawn [<place> ...]` (every drafted place by default): each base whose model holds shapes the game draws while the studio draws nothing (a model not read, a thing named like a marker taken for one), with its refs; a view whose subject holds one says so in its answer (`undrawn`, `warning`): judge that piece in the game, never from the still |
| What the game never draws (markers, collision boxes, triggers) | any view with `--helpers`, each labelled |
| Why a door or deck is cut off; where the built mesh breaks | `probe --mesh [<a> <b>]`; any view with `--mesh` (doors and street points judged by the build check's own rule) |
| Anything inside a room | `in <room> <verb> ...` (below) |

## The cold look

Before a picture is judged against its brief, it is read as a stranger would read it, with the brief put away.
Say in words what is in the picture, thing by thing and surface by surface, as if describing it to someone who
cannot see it; only then ask whether it is what was wanted. A room can hold everything its brief asked for and
still be plainly wrong.

**Read it tile by tile.** A fault hides at whole-picture size: a basin on a chair seat, a plank through a barrel
and a dish floating in an oven's mouth were all in one still that had been read whole and passed. Cut every still
that is judged, from the studio or from the game, into six enlarged tiles (a 3 by 2 grid, 40 px of overlap,
enlarged three times, `python -m tools.places look tiles <image>`) and read each tile on its own. For each tile write the list of every thing in it, and for
each thing what it rests on and whether a person would have put it there. A thing on a seat, on the floor of a
walkway, in the air, through another thing, or twice over is a fault until it is proven otherwise. The lists go
with the stills at hand-over; a room or a view without them is not handed over. A room is read from at least three
views: from its door, from the opposite corner, and close on its hearth, counter or other centre. A thing with depth
that is judged is seen from at least two directions about 90 degrees apart (and once from low or above where height
matters) before it is called a fault or called fine.

Ask of every thing and every surface in view:
- **Would it be here?** An outdoor campfire of logs and field stones does not burn on a timber floor; a house has
  a hearth built for it. A market stall does not stand in a bedroom. A thing made for outdoors, for another
  culture, for another trade or for a ruin is named.
- **What holds it up, and what does it stand on?** A pot hangs from a hook on a beam or a spit over the fire; a
  lantern from a bracket; a shelf from a wall. Nothing hangs from the air, and nothing rests a hand's width above
  or inside its surface.
- **What is it made of?** Each wall, floor and roof reads as a material with its own grain (boards, timber,
  cracked mud, wattle, reed, root). An open field of one plain colour, of any colour, is a fault of the room even
  where the game draws it so (glazed or painted plaster panels): take a plan without such panels, or face each
  panel as a builder of the town would (plank walling, woven reed or mat panels, hides, nets, shelves, hangings),
  varied from room to room. `look materials` names what a surface is.
- **Is it whole and in use?** A fire that is meant to burn is lit and lights the room; a fire ring that is "off"
  is a dead prop. A bed has its bedding, a table its settings, a counter its goods.
- **Is the scale right** against the 1.8 m figure: doors, tables, seats, the room itself.
- **Where does the light come from?** Every glow has a fixture; every fixture glows.
- **What is left over from the source** that tells another story, and what is missing that any such room has.
- **What would the owner say in the first three seconds?** Write that sentence. If it is a complaint, the room is
  not done.

The same look is how Bethesda's own room of the kind is read: open a vanilla room of the same use (an inn's
common room, a smith's shop, a temple) and say how it solves the same thing (the fire pit sunk in a stone-edged
bed in the floor, the pot on an iron arm), then do the same with the pieces held.

A second pair of eyes that has not seen the brief finds what the maker cannot: before a room or a view is handed
over, a `reader` agent is given only the stills and asked what is odd, wrong or unfinished in each, as a player.
Its list is answered item by item: cured, or shown to be the viewer and not the place.

After the cold look, the [reviewer's sheet](../../../docs/design/reviewers-sheet.md) is read over the same stills:
its questions are what Project Tamriel's reviewers and Bethesda's own rooms and towns teach to look for. Its first
table says what a still cannot show (fire, glows drawn as bulbs, light, the backdrop past an open side, people) and
how to tell the viewer from a real fault in one step; a question marked for the game goes on the walk sheet.

## Working a fault

1. `overview`, `probe --all` and `measure`; the measure table's flags are the fault list to start from. A probe
   fault seen to be the source's own arrangement and reading as built (posts on roots, a span's end on a deck) is
   accepted in `place.json` `draft.accepted_faults` `[{id, fault, why}]`: listed apart, drawn without red.
2. For each fault a `section` through it; `pick` anything in the image the probe did not name. A fault seen in a
   game still is found from the still's own stand: `at <x,y,z> --stand <the still's pos, eye 120 up> --plain`, then
   `pick` at the fault's pixel; the answer's `ground` is the world point to cure, never a point guessed from the
   still.
3. `snapshot <name>`; act with a hand and its `--view`: `move <thing> dx dy dz`, `turn <thing> deg`, `tilt <piece> deg` (about its own across axis, front end down) and `roll <piece> deg` (about its own length), `sink <thing>
   [units | --until-feet-buried [--depth 8] [--force]]` (the mesh's feet go that deep; over 200 is refused without --force), `delete <thing>`, `duplicate <thing> [dx dy] --why "<why>"`, `swap <piece> <base> [--same] --why "<why>"` (the piece's model changed for another held base, keeping its id, pose, owner and seat, its new mesh's underside where the old one's was; the session's views draw it as its new model at once, so swap, look and decide in one sitting and commit only what you keep; the answer lists what the new mesh cuts into: `place-adapt`, the swap pass), `place <base> <x,y[,z]> [--rot deg] [--above dz [--on surface|ground]] [--radius r] [--within <id>] --why "<why>"` (one piece of any base, of its own kind; a marker or furniture `--above` sits on the walked surface of a deck or platform over the ground there, `--on ground` for the terrain under it; a sound marker (a SOUN, drawn as a green bulb with a ring where it falls silent) takes `--radius` to be heard nearer or farther than its sound's own; `--within` the thing it rests in: an egg in its nest or pool, a basket on a stall), `flush <base> <target ref> <heading deg | x,y[,z]> [--height h | --roof [--along d]] [--scale s] [--sink d] [--roll deg] [--face +y|-y|+x|-x] --why "<why>"` (a window into a mud wall, a sign or hanging onto a wall or post, a chimney onto a roof: a ray from outside at the target's floor plus `--height`, aimed at its centre from the heading or the point, strikes the target's real triangles; the piece's face (its model +y unless `--face`) turns along the normal there, stays as upright as the face allows, so a wall leaning in tilts it back with it, turns `--roll` about the normal, and its back goes `--sink` into the surface; `--roof` casts straight down at the point or `--along` units out on the heading, stands the piece upright turned `--roll`, its underside at the lowest roof under its footprint less `--sink`; the answer prints the hit, the normal and what was struck; "no hit" when nothing is struck, refused naming the other ref when that is struck first), `steps <deck,
   structure, walkway or door> <point or thing>`, `land <x,y> <radius> <dz> --why "<why>"` (raise or lower the ground
   inside the footprint, eased to nothing at the radius, refused past the land bound: a mud mound under legs that
   stop short, a ramp to an added door; when a mound would need more, bring the unit down instead; `land <x,y>
   <radius> --level <z>` makes the inner part level at z for a square, eased back at the radius). A structure named by its unit id (`units <place>`, `place-site`) moves, turns or sinks whole, and a house's body
   is never moved without its deck unless `--piece` is given. A piece named by its exact id that is not a building
   moves or sinks with only what rests on it (a cup on the plate, the plates on the table: most of a thing's bottom
   within 10 units over the piece's real triangles), never its neighbours or what it stands on; the answer's
   `carried` lists what rode and `left` what touches it and stayed. Read both before the next stroke: `left` is
   right for a plate among plates; when the named piece truly holds the `left` rows up (a post hung with a lamp),
   `undo` and repeat with `--with-touching`; `--piece` moves the piece alone. `move` and
   `sink` answer with each deck's height over the ground before and after, which is the number to judge; a move's
   after tile is the same camera carried with the thing, so it shows the thing at its new spot. After every move,
   look at the thing where it now is (`at <thing>` from two sides) and `probe` its height over the real ground
   there: a move keeps the height it had. A copy
   is seated where it stands and carries the reason you give it. `steps` lays one flight of the place's own kit
   from the deck edge facing the point down to the ground. Seat by sinking; never stretch.
4. `probe <thing>` to prove it held, and `survey <place> --changed` after every structure placed or changed
   (seconds a structure on a warm daemon); `survey <place>` of the whole after each group. When two fixes compete, `compare` them on one view, keep the better,
   `restore` it; `undo` takes back a stroke.
5. `look commit -m "<why>"` writes the session into the place files as the agent's draft edits
   (`agent-edits/<save_id>.json`), never over a row of an owner's finalised save (those strokes are listed in
   `left_for_owner`). A new piece's id carries the lane's two-letter tag after its number (`helstrom.LOOK123KQPLACE`),
   so two lanes working one place never mint the same form id; never write a LOOK id by hand. Commit the place files
   by path.

A door is read, seated and restored by its own verbs, each a hand of [place-doors](../place-doors/SKILL.md):
`doors [<door> ...]` reads each door of the space (outside or in a room) as the door check does, with every number,
the findings and how the door departs from its maker's sitting; `restoredoor <door> [--frame <frame>] --why "<why>"`
puts back the leaf its building's maker set, at its sitting relative to the building; `seatdoor` and `fitleaf` serve
only an opening no source building owns (a quest hatch, a kit room's inner door), set as its kit or source pairs it.

Faults with a known cause:

- **Missing bases** across many pieces: the draft bundle is older than the catalogue. Rebuild it with
  `python -m tools.places draft-bundle <place_id> --force` and probe again.
- **A lantern in the air**: its tree moved; `draft hang` (`place-dressing`).
- **A piece floating over a pruned floor or a moved deck**: sink or move its whole structure, never the piece alone.

A stage run rewrites the rows it owns: commit the look session first.

## Inside a room

`look <place> in <room> <verb> ...` runs every verb inside a room, named by its space id or the name its door
shows; `door` names its way out. A daemon whose first call is inside a room loads that room alone (its rows, its
own light, the bases it uses; never the town, its land or its source): work a room's whole pass with `in <room>`
calls, one room after another, and make a call outside only when the pass needs the outside, since from then on
the daemon holds the whole place. The room is drawn in its own light, as the game lights it (`--lit`
adds a neutral fill for judging shape; the plan from above always has it); its shell (walls, a cave dome round it) is the backdrop, never a
blocker, and its plan view is framed on its furnishing with what roofs it left out.

1. `in <room> overview`: from above with the ceiling cut away, and from where the way in lands at eye height,
   facing as the arrival turns the player (what the game shows first). `overview --walls` is the room's sheet: those
   two and each wall at eye height from the furnished middle, six tiles in one call; it is the look a room's work is
   judged by (`place-dressing`, Working a room in a few calls).
2. `in <room> probe --all` (where floors stack, as in a ship's hold under its deck, each piece is judged against the
   floor under it): floating and unresolved pieces, a door with no floor, and every **opening onto the
   void** (a cut room's edge left open, a hole in the shell), each with the side it lies to and where. An opening
   seen only from floor behind a closed door is one the player meets only by opening it: say which.
3. `in <room> at <thing> --eye` for what a player sees; `in <room> walk door <thing>` from the way in.
4. The hands work there as outside; a copy keeps its height.
5. `python -m tools.places interiors <place> check --space <room> --session` (it loads that room alone): floaters, hard things cut into
   another or into a wall, loose things alone, ruled rows, scale against the rule, picked-up things sunk into a
   table, shelf or wall's collision (thrown: the game pushes them out to the floor at cell load, though the studio
   draws them in place; lift them clear), furniture half on a rug, books
   doubled or too many, more than two tapestry designs and kit pieces off the grid, of what the hands placed, moved
   or swapped (`--all` reads the source's own too); `interiors <place> alike` for rooms that are near copies
   (`place-rooms`).

### The hand-over look: a room

Each furnished room is judged by eye from its way in, from the far side and close to each surface, before and
after the pass: first the cold look, then the reviewer's sheet's questions for a room, then these lines (the tools
cannot see them):

1. Who lives here reads at once: their trade, how many, their wealth and their culture, and one or two things that
   tell their story.
2. One culture's set and one wealth band, or the household's reason for the exception; tableware and soft goods of
   that culture and band (`docs/design/room-goods.md`).
3. Enough clutter for the household and no more, against a comparable room of Skyrim's or the source's: a poor
   hut sparse, a trader's house full; nothing laid out by arithmetic.
4. Every small thing rests on its surface: from close by on two sides its lower edge meets the surface, no light
   under it and nothing of it hidden; soft things sag where they lie and show no untextured underside.
5. Books shelved as if read; hangings one design or two; rugs with the furniture wholly on or off them.
6. Light: every piece of furniture lit by one of the room's lights, nothing pressed to a flame, the room warm
   if it is lived in and dark between lights if it is a ruin or a cave.
7. The room fits its building outside and its door faces the way the outside door does (`place-rooms`, Fitting the
   building outside).
8. It can be walked: from the door to every bed, seat and work spot, round every piece, up every stair.
9. It is no copy of another room, of this place or its source.

## The hand-over look

Before a place goes to the owner (the bar in `place-system`):

1. `probe --all` reports nothing open.
   `look materials <place>` lists nothing, or only what no held texture can mend.
2. `survey <place>` and `survey <place> --all` (every unit, one sheet each, in one call), every tile good or
   struck through with its reason; for each room a story needs, its `in <room> overview` and `probe --all`; each
   furnished room passes The hand-over look: a room (above).
3. `playwalk` of the whole place (one tour past every door, stall, station, the Hist and quest spot; its plan's counts print first) and `playwalk --rooms`; read the forward filmstrip of the tour, then its strips.
   A red struck tile is the camera's: judge nothing from it. An orange PLACE tile (the way passes through a piece,
   a door opens onto a wall, no boards under a bridge, the void in a room) is a fault: fix it. Every "cannot be
   walked to" is a fault for `place-streets`. Grass on a street or at a door is judged on the `strip` sheets, which
   draw it, and in the game (`place-walk`).
   Read the tour at full size.
4. Read every image. A room's or a place's stills go to an `inspector` agent first (the stills, one line naming the
   kind of place, a path for its reading): it cuts each into tiles with `look tiles <image>` and writes a table per
   tile of every thing, what it rests on and its fault. Its tables go with the hand-over; a room without them is
   not handed over. Match each sentence of the record's `look` to an image that shows it; name each line not yet
   met in the hand-over.
5. Judge the whole, by the cold look and then the reviewer's sheet's questions for a building, a street, a way in
   and a whole town: does it read as the record's place sitting naturally on our land? If not, go back to the skill
   that owns what is wrong.
6. Then the walk in the game (`place-walk`): what the studio cannot show (fade-in, physics, light, music, door
   text) is judged there, before the owner sees the place.
7. The owner captures: each side at eye level, each structure the record names, each room a story needs, saved in
   one folder the hand-over names. A view you compose yourself is `at <thing> --stand x,y,z --plain`: the eye where
   you put it, nothing drawn over the image; its verdict stays in the JSON, and you judge the picture.

## The machine

The first call starts the daemon, admitted by the machine's memory for what it opens: a place, or one room of it
(`look daemon <place> room <space>`, each room its own measured peak); a call for more than it was admitted for
(another place, the outside of a place whose room it holds) restarts it for that. Numbers and hands (probe, move, commit, undo) run on its scene alone; its studio
server and headless browser start with the first call that draws, so a room's daemon that only probes and moves
holds its scene and no more. It holds that memory until it leaves: 15 minutes after its last call inside a room (5 outside), a
memory ask honoured only after a minute with no call, or when the agent session ends; a call made inside a job_guard
job starts it in a scope of its own, so it outlives that job and the next call finds it warm. Every agent that looked (a place or a source) runs `look stop` (with no place;
`look --source stop` for a source's) as the last step before it returns. The pictures and the numbers both draw the place's working files with
the session's strokes on them, so the loop is edit, look, and commit only what you keep; each still's caption and
each answer's `drew_from` say which (`commit <sha>`, or `working files (uncommitted changes) on <sha>`). The daemon
reloads by itself when the place files change. Each checkout has its own daemon, session and port. Every call is logged to
`out/places/look/<tree>/session.log`.
