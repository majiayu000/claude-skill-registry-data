---
name: place-dressing
description: A place's rooms dressed - each room furnished by hand for its household (furniture, clutter, tableware, things seated on real surfaces, no floaters, bleeders or lone things), no wall a player sees one plain colour, where people spend the day (seats and idle markers), point sounds, and the source's collision boxes and triggers. Use when a room is furnished or refurnished, a wall reads as one colour, a seat or idle spot is wanted, or an invisible wall is judged.
---

# Furnishing the rooms

Stages: `primitives`. Part of step 9 of the place path ([place-system](../place-system/SKILL.md)): light and fire are `place-light`, signs and banners `place-signs`, sap, stations and things outdoors `place-grounds`. What the baseline carried from the source (its collision boxes) stays as it came.

## Furnishing a room

Where a piece (a building, a frame, a leaf, a fixture, a piece of furniture) is used in more than one mod, how and where it is used (its leaf, offset, scale, setting, what stands with it) is read from a mod other than Black Marsh & Valenwood first; Black Marsh & Valenwood's own use of it is followed only when no other mod uses that piece.

Every room of every interior, carried or made, is dressed by hand for what it is in the game, for the household
`place-rooms` gave it; a carried room is never stripped to start again. Each room goes round one loop:

- **Inventory**: `look <place> in <room> overview --walls` (the room's sheet: plan, door view, each wall) and
  `interiors <place> check --space <room>`.
- **Analyse**: hold each thing against the room's use and household (the rules below): what serves it, what belongs to
  another use or culture, what is missing, what is out of place.
- **Plan on paper**: from the sheet's plan (its coordinates) and the check, write every removal, move and addition with its spot
  (x,y,z on a named surface) before touching the room, by the rules below and the interior guidance (`place-rooms`,
  [room goods](../../../docs/design/room-goods.md)).
- **Implement in one batch**: every hand of the plan in a scratch session, `probe` after each placing (numbers,
  seconds; never a still), then `settle` the room once.
- **One look, mend, one look**: `interiors <place> check --space <room> --session`, then the room's sheet again;
  mend what both show, then `at <thing> --eye` only for the few things the sheet cannot settle (a thing seated on a
  rough top, a vignette); the hand-over look last.

**Working a room in a few calls.** A still is the dear call (a render, seconds to minutes when the machine is busy); a number is cheap. A room is done
in about four looks: the sheet to inventory it, the sheet after the batch, `at` for the one or two close questions,
and the hand-over sheet. Placing is judged by `probe`, `settle` and the check (real triangles, numbers); a still is
taken to judge what numbers cannot (how the room reads, a thing's seat by eye), never once per piece. Keep calling:
the viewer stays up while calls come within a minute of each other and leaves after five idle minutes, so a room is
worked through without long pauses between its calls.

The room is judged looking from the way in at eye
level (`look <place> in <room> overview`, `at <thing> --eye`, `--lit` to judge shape). The tools are the hands
(`move`, `turn`, `tilt`, `roll`, `sink`, `scale`, `delete`, `duplicate`, `swap`, `place --within`) in a scratch session.
The shell is right first (`place-rooms`, Fitting the building outside), and the large pieces are settled before
anything goes on them. Whatever rests on a piece, hangs from it or stands in it moves with it, always: move a stall,
a table or a shelf only with `look move` (named by its id it carries what rests on it, each board of a shelf
included, and lists in `left` what only touches it; `place-look`, step 3), never by writing a new `pos` on its row by hand. The draft check (15f, `python -m
tools.places.riders <place>`) names every source piece a moved carrier left behind and does not bear where it now stands;
`riders <place> --carry` moves each by its carrier's shift. A trader's stall or counter is dressed with the
trader's own goods (`place-stock`, Goods on show), never with the source's display pieces.

1. **Who lives here decides it.** Read the household's people (`place-people`): trade, wealth band, culture, the
   line of story, and how many sleep here and of which sex and age. Lay the large furniture first, to set each
   part's use (beds or mats, the hearth and its pot, the table, the workbench, the store); then the small things on
   the surfaces; then a vignette or two that tells something of them (a net half mended over a stool, two cups and a
   bowl for a visitor, a sick child's mat by the fire, a drinker's jugs by his bed and his tally of debts on the
   table). The furniture says who sleeps here: one bed and two mats is a mother and her young; a double bed and a
   floor mat are a couple and their grown child; a chest of women's clothes beside a smaller one of men's tells a
   house of more women than men. Each household's rooms hold at least one thing of its own trade or story that no
   other room of the place holds, read from its people rows and the place record's `idea` and `look` notes; the
   household's trade reads from the arrival view (a net loft's nets, a trapper's hides, a raftwright's tools), not
   only from a corner the player must walk to.
2. **One set, one band.** One culture's set and one wealth band per room, unless the household gives the reason (a
   trader's one foreign piece, a border family, a servant's cot in a rich house); a poor home may hold one or two
   better pieces, a gift or an heirloom, never a rich man's set. Sleeping follows the dwelling: a hut, a raft or a
   stilt deck over water sleeps on hammocks, mats, hay and bedrolls; over water, hammocks and mats only; a bed is a
   richer house's. Floor covers in a marsh house are reed and grass mats, reeds and woven rugs where we hold
   them, never fur: the swap pass (`place-adapt`) judges floor pelts as it judges fur bedding, with the candidates
   tool. Tableware and soft goods by culture and band: [room goods](../../../docs/design/room-goods.md), one row per culture, each
   piece marked canon, extrapolated or chosen from what we hold; take the row, and what tells that culture apart.
3. **Things stand by something.** Floor-standing things stand against a wall or furniture (within about a metre, as
   96% do in Skyrim's houses); small things go in groups of three or more on a surface or a shelf; nothing stands
   alone in the middle of the floor or in a way. Stacks lean and vary: a heap of baskets each turned its own way.
   Shelved books look read: leaning on each other, at different depths, some laid flat, broken by a bookend, a pot
   or a candle of the room's own set, never a row squared to the shelf edge. Hangings: one tapestry or banner
   design in a room, or two alternating; a great hall may hold more; each hung centred on its wall section, its pole
   and cords clear of the beams and ceiling. A loose thing that looks takeable is either an item a player takes or a
   fixed static, never a moveable static made as clutter (a rag, a hook, a pot, a skull, a chisel: Skyrim's MSTT),
   which rolls when nudged and gives no prompt: swap it for the item of its model (`look swap`, the candidates tool),
   a static of it (Skyrim keeps one for most clutter pots: `RuinsPot02` has `RuinsPot02Static`), or take it out. A
   pot hung on a cook fire's spit (`SpitPotOpen01`) is hinged to its hook in its model and swings as a lantern does:
   it stays. The build's `takeable` check fails one, and a thing to take or open whose record carries no name.
4. **Lay each thing as it rests under gravity.** A fish, a blade, a tool or a feather lies on its side, its thinnest
   axis upright; a jar, a bottle or a bundle stands on a face of its own shape that holds its centre over what it
   stands on, never on a point, an edge or its fins. Choose the face from the mesh, never its bounds:
   `python -m tools.places.rest <place> [--space <room>]` names every laid thing that does not rest so, and the draft
   check fails it. A thing set as it is used (a rope, a stake, a woven panel, a book on a shelf) is not laid. Turn a
   thing only to set it as the thing rests, never to make the studio's drawing of it look right: where a model's own
   bounds (OBND, in the catalogue) and its drawn box disagree by a turn, the drawing is at fault; report it to the
   process lane and leave the row as the thing rests in the game.
   **Seat each thing on the real surface.** Choose the spot first, from above, against everything that already
   stands on the surface or reaches over it: `look in <room> at <surface> --top` shows the surface's real faces and
   every piece there (candles and their holders, a floor lamp's top at the counter's edge, the goods already laid,
   the source's own clutter); under a roof or an awning, `at <surface> --stand x,y,z` from where a buyer stands
   looks down on it instead. The spot is a stretch flat enough that the thing's whole base rests on one face, with
   its whole length and width clear of every one of those pieces and of the surface's edge; a long thing (a blade, a
   staff) needs the longest clear stretch, measured before it is laid (the uneven tops of rough marsh furniture
   have few such spots). What stood there first stays as it stood: a thing with no clear stretch goes to another
   surface. `look place <base> <x,y,z> --within <what it rests on>`, then `probe` it: its feet meet the surface with
   neither gap nor cut, and its `crosses` is empty (every piece its real triangles pass through, however thin, a
   lit candle among them). On a sloped or uneven top, `tilt` and
   `roll` in small steps (a degree, then a tenth), dropping it again (`sink` to contact) whenever it floats, until it
   rests flat; then `at <thing> --eye` from close by on two sides: the thing's lower edge meets the surface's edge,
   with no light under it and nothing of it hidden in the surface. Turn it about the vertical last, freely. Practise
   on round and square things before bones and skulls, which need the turn first and all three axes.
5. **Soft things give, hard things never.** A sack or a pillow sinks a little into what it leans on or lies on, as a
   filled sack would, but never along its sewn seam and never into the floor so its seam vanishes; a cushion sinks
   into nothing and nothing sinks into it but a sack or a pillow. Clothing laid on a chest or a bed may sink a little,
   and its underside (seldom textured) never shows from any angle: look from below eye height. A thick rug sinks
   into the floor, a fringed one until its fringe barely clears it; nothing on a rug sinks into it, and furniture
   stands wholly on or wholly off a rug. A round-bottomed bowl or pot is first set level by its own base, then sunk
   the same small depth everywhere in the room, never so deep the surface shows through its bottom. A thing that
   lies on another for real (a pelt over a chair, a net over a rail) is placed lying, never left to fall.
6. **Scale.** A thing a player can pick up keeps scale 1 (dropped again, it comes back at 1); crates, barrels,
   chests and strongboxes are never scaled; furniture not under 0.9; baskets, urns and jars 0.9 to 1.1; sacks not
   under 0.75 (a small sack is its own piece); plants and rocks freely. To fit a rug or floor cover to its room,
   move it first, then swap it for a held one of the right size (`look swap`, the candidates tool); only a cover
   that neither move nor swap can fit is scaled by hand (`look scale <piece> <s>`, which refuses furniture, standard
   containers and what a player picks up), and within Skyrim's own range so the weave does not stretch: 0.9 to
   1.5 (nine in ten of the 295 rugs in Skyrim's interiors we hold; never past 2.1, its largest). A source's cover
   already scaled past that is drawn back toward it, never further out.
7. **Lights in a room.** A room is lit by its fixtures as `place-light` (A room's light) lays it: its template, the
   strength of each light, how many reach one spot. Dressing keeps a thing a hand's breadth off a flame or a lamp's
   glass (a pot pressed to a candle reads as burning), and a hearth with its fuel and flame: logs or peat under a
   lit fire, the pot on a hook or an arm over it, never a pot over a glow disc or kindling stacked above the flame.
8. **Keep it walkable.** The way from the door to every bed, seat and work spot stays open (`in <room> walk door
   <thing>`, `playwalk --rooms`); a moved piece that blocks the room's walking mesh is moved again (`place-streets`,
   A room's walking mesh). In a carried room, set every bed, seat and work piece where the maker's own walking mesh
   reaches (beside the floor it meshed, never under a gallery or in a corner it left out): one piece off it and the
   build meshes the room afresh from its collision, which can drop the maker's stair to a loft and leave the loft's
   sleepers on an island. The build's note names each piece off it (`the source's navmesh misses ...`); move it back
   on, then `python -m tools.places reach <place> --space <room>` from the door to each bed. The interiors check's `blocking` names furniture at a stair's head or foot, a doorway or
   an arrival (each with its distance in units and metres), and a bed standing free of every wall; each is moved
   until the check is quiet.
9. **Settle the seats.** Place each piece by hand where it belongs, near enough; then `python -m tools.places
   interiors <place> settle --space <room> [--ids <id> ...]` finishes every seat at once from the meshes' real
   triangles: each piece drops (or comes up out of a sink) onto the surface truly under it (floor, table top, shelf
   board) and moves the least distance out of a wall or a neighbour, keeping its heading, never through a wall and
   never off its surface. A light (a candle, a lamp) is no neighbour to it: a thing set across one stays across it,
   so the spot is chosen clear of every light by hand (step 4). Only a surface meant to bear the piece holds it: the
   room's floor bears anything; a table, shelf, counter, desk, cupboard, chest, crate, barrel or bench bears small
   things on it, and an open
   basket, bowl, tub, trough or nest bears small things in it, never furniture (no
   chair on a table, no bed on a bed); a thing merely underneath bears nothing. It never chooses a spot: a piece it
   cannot clear stays exactly where you put it and is reported with what it still cuts, and is yours to move. A pot, cauldron or spit over its fire or stand is left as you set it, and
   the fire is never an obstacle to it; a thing standing on a table rides on it. It leaves alone the room's shell,
   walls, frames, beams and doors, a thing set on a wall (flat, upright, its face against the wall; a flat thing lying level is on a surface: a mat, a hide, a
   runner, a net, hung game), a lantern or rope with no surface under its foot (a lantern on a table is seated), a piece whose
   fault is accepted (`draft.accepted_faults`) and a row the owner placed. With no `--ids` it settles the hand's own
   furnishing of the room. Its moves are one stroke in the look session: look, `look undo` what you do not keep,
   then `look commit`; `--dry` only reports, `--commit "<why>"` writes it as your draft edit at once.
10. **Check, then look.** `python -m tools.places interiors <place> check --space <room> --session` names every
   floater, every hard thing cut into another or into a wall, every piece of ours whose real triangles pass through
   another's (`crosses`: a blade through a candle), every loose thing alone, every ruled row, every
   piece scaled against the rule of 6, every furniture piece half on a rug, two copies of one book or more than
   three books in a home, more than two tapestry designs, a kit's shell piece off its grid, and a light whose spot too many lights reach;
   mend each. It also
   says whether the room holds more pieces than nine in ten of Skyrim's own interiors (`over_refs`: then thin it, or
   split a great room in two cells) and whether it has a north marker. `interiors <place> alike` confirms the room
   is no copy of another. Then the hand-over look for a room (`place-look`, The hand-over look: a room); commit the
   session (`look commit`) room by room.

Never copy a whole arrangement from another room or source (take single pieces, never a set laid out); clutter
only as the household needs, judged by eye against Skyrim's comparable rooms, never to a count. Never build a piece
we lack out of others (chairs bled through a wall to make a shelf, a heap of small rocks for a stair): take another
held piece that does the job, or name the gap to the lead.

## Walls of one colour

No wall, floor or ceiling a player sees is one plain colour, and one plain board laid over every wall is one plain
colour too. The cheapest cure is the plan: before carrying, take the candidate plan with the least glaze and stone
that suits the household (`place-rooms`, The plan); a room that needs no facing is an hour's work, a faced one
two to three. A carried plan whose shell has glazed plaster (`interiors <place> surfaces --space <room> --planes`
lists every glazed wall plane: which way it faces, where it stands, its extent and area) has each field faced so
that no open glaze wider than a hand shows from anywhere a player stands, and faced as a builder frames a wall:

- **The frame.** A post at each corner and at each panel's end, and a horizontal rail along every join between
  rows of facing (Murkmire's cypress beams and platform pillars), the rows meeting or overlapping behind it so no
  seam of plaster shows above or below the rail. The rail and posts make a wall read as built and are where things
  hang.
- **Below the rail**, boards as a dado.
- **Above the rail**, by the household's trade, and no two walls of a room alike: woven reed and mat panels for a
  healer; hides and feather strings for a hide or feather trader; carved and half-finished boards, hides stretched to
  dry, tool racks and a woven mat for carvers; cloth and loom hangings for weavers; nets for a net loft; a wall left
  as reed or daub. A side room or alcove takes a facing other than its hall's. The plain board is used least where
  the eye lands first from the door.
- **Breaks.** Inside one wall, break a long run where the household would: shelves with bowls and jars, hung strings
  of fish, peppers and herbs, a net, a hide, a banner, each hung from a peg, the rail or a post.

A woven reed or mat facing shows the glaze through its weave, so it hangs over boards, never straight on the glaze.
Murkmire's plank walls are one flat face a few units off their origin: measure the face against the wall's plane,
so it stands in front of the glaze, never in it or behind it. Each facing piece stands upright 3 off the wall on its
glazed side.

**The door surround first.** A door is the first thing a player sees of a room, and the wall round it is boarded
before any other: boards on both sides up to the frame's outer edge, from the floor, and a board over the frame's
head, all behind the frame's face so the door still sits in its wall as it sat in the bare one, never across the
leaf. Where furniture stands too near a jamb for a board, a post (a platform pillar) closes the strip between the
frame and the furniture.

**Then every field, and every seam.** `interiors <place> surfaces --space <room> --open [--session]` lists every
patch of glaze still seen from straight on and from a slant: its side, where it stands, its extent and area, and
`door` on a patch in a door's surround. Cover each one: a field with boards; a seam between rows of facing, or a
strip at the floor or under a ceiling, with a thin board flat over it (a rail in front of a seam frames it, but the
seam still shows above and below the rail from a slant); a door's reveal with a frame. A facing piece never stands
inside furniture: set the board behind it 3 off the wall and move the furniture forward against the facing, or use
a post.

**Then the doors and the look.** `python -m tools.places.draft.doors <place>` reads every door again. A door it
now reads proud of its wall or sunk in it is judged against a facing piece near it (a board on the next wall can be
taken for the wall round the door): take the pieces near it out one at a time until the reading clears, and set
that one back or leave it out. Look at every door of every faced room from the room at eye height, straight on and
from a slant (`look <place> in <room> at <door> --eye --stand x,y --face deg --lit`), and at the room from its far
corners; read each still for bare plaster before calling the room faced.

The draft check holds every room of ours to this: a patch of open glaze over 1.5 m2 fails it (a faced wall leaves
only edge patches under that), and so does any open glaze in a door's surround, however small. A glazed room
carried before it is faced is listed in the place's `glaze_owed.jsonl` with its open area, held there and never
worse, and its row goes the day it is faced; a room a player can see is never left owed once its facing is begun.

## Where people spend the day

People do what the place lets them do: a sandbox uses the idle markers, seats and work furniture within its radius,
and with none there a person stands. Each place carries, per resident (guards apart), at least 1.5 idle markers, 3
seats and 0.7 to 2 pieces of work furniture ([town-life rule 33](../../../docs/research/skyrim/town-life.md)); a third
of a village's or camp's outdoors.

1. `python -m tools.places.life handwork <place>` lists the faults and proposes spots: a warm-hands marker and a seat
   by every fire, a browse marker at every stall or counter, a look-far marker at the end of every jetty.
2. Judge each spot by eye in the studio scene and place it by hand: the marker stands on the walking mesh, inside the
   radius of the sandbox meant to use it, facing what it plays at. Work furniture stands at least half a metre clear
   of a rail or wall beyond it: a worker leans over the bench as they hammer, and a rail at its far edge takes their
   head.
3. An idle marker plays at a thing: warm-hands at a lit fire, spit or brazier within 3.7 m; browse at a stall,
   counter or table; chopping at a block; a lean at a wall. A marker carried without its thing drawn (its fire's
   enable parent left disabled, or the fire pruned) is a person acting at nothing: give it its thing or take it out.
4. The marsh kit: SweepIdleMarker, BrowseIdleMarker, IdleFarmingMarker, WarmHandsIdleMarker (and its stand and
   crouch kin), LookFarMarker, PrayerIdleMarker, King of the Murkmire's PrayCrouchedSandboxMarker at the Hist,
   SitLedgeMarker and SitCrossLeggedMarker, the chopping block and the Cypress block, the tanning rack, the Argonian
   cooking pot and spit, NPCCarpentersWorkbench, HammerTableMarker and HammerWallMarker, the alchemy workbench,
   WoodPileCypress, King of the Murkmire's ALPA rustic chairs, benches and beds, and the fish rack. Net-mending is
   SitCrossLegged with a net beside it; reed-cutting the chopping block; drying fish the tanning rack; boat work the
   carpenter's bench with a boat on its rack beside it (Black Marsh's `01boatracked`); watching the water LookFar.
   A trade the record promises shows its work at its worker's spot: the thing being made or mended lies there, so a
   player who walks up sees the trade before anyone names it.
5. Run `life check` again: the floors met, every marker with its thing.

## Point sounds

The place record (`look`, `economy`) and its people's stations say where the place is heard. Lay Skyrim's own sound markers there
(vanilla `SOUN` records, placed refs, no art), the kinds Skyrim's towns use most (`newworld/sources/life/skyrim_towns.json`,
`sound_bases`): boats lapping at a landing or jetty (`AMBWaterBoatLapExteriorSmallLP`), water through a weir or over
rapids (`AMBWaterfallRapidsSmall`), the inn's bed at its door and inside (`AMBTavernExteriorLP`,
`AMBTavernInteriorA2DLP`), embers at a fire (`FXFireEmbers02LP`). Skyrim's cities place 13 to 72, its towns 3 to 54;
a camp needs two or three. A forge or a market is heard from its people at work, never from a marker. The region's
bed and the music are the world's and the sound design's (`docs/design/soundscape.md`, `docs/design/music.md`): a
place's music cells set the place's music themselves, so a town plays its own music inside its streets; the walk
listens for it (`place-walk`).

## Collision boxes and triggers

The baseline carries the source's collision boxes; `draft primitives` keeps one that touches a kept piece (a
balcony wall, a doorway plug) and drops one that met only the source's ground or a pruned piece (look with
`--helpers`). A wall for a ledge people would fall from is added with its own reason. A trigger whose script reaches no kept piece is dropped; a trap's trigger
stays with its trap. The build's `primitives` check enforces both.
