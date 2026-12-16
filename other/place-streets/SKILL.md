---
name: place-streets
description: A place's walking - a town's plan (ways in from the world's roads, a main street, lanes to every porch, real squares), the world's road and every walk kept clear, the source's own walking mesh carried by the build, what each hand change (delete, move, add, land brush) does to it, spurs and flights to what is added, carried walks and patrols, and how to read a streets, doors, navmesh or reach failure. Use when a walk, door arrival or patrol is judged, when something stands in a road or a walk, when a streets, doors or navmesh check fails, and when something added needs a way to it.
---

# Walks and the walking mesh

Step 6 of the place path ([place-system](../place-system/SKILL.md)).

## Walks first, then everything keeps off them

A place's ways are laid first and kept clear: the world's road through it as the ground paints it, each street,
path, walkway, boardwalk and gangplank of its own (`paths.jsonl`), and the way from each door's arrival to the
nearest of them. Everything else (buildings, tents, fires and cooking gear, stalls, furniture, crates, reed and
wood stacks, rigging, trees, a creature's quest spot, a person's fixed stop) stands off them, across the way's
walking width and a shoulder, from a step's height to a head's (`tools/places/ways.py`). A thing stands in a way
only when it is meant to stop traffic, and then it says so: `blocks_way` on the ref ("a toll gate that stops the
road"), or the path's `blocked_by` {id: reason} ("a barricade the quest clears", "the jetty's mooring posts either
side of its deck"). A thing placed by hand near a door (an apron's crates, a lamp, a sign) goes beside the door, off
the line from the door to its lane and off the lane itself: `python -m tools.places ways <place>` lists anything in
a way in seconds, so it is run after placing and before landing.

- A thing stands in a way where the built walking mesh runs under it: a fence, rail or post the mesh goes round is
  the walk's edge, a surface the mesh runs on is walked on, a tree blocks with its trunk and roots only, and
  hanging fixtures, ground pieces, moss, ferns and vines never block. A ship's rigging, shrouds and stays are not
  hanging fixtures: a line that comes down to the deck or rail between step and head height across a way off the
  ship, along its deck or over a boarding plank blocks it; move the plank or the way to where no line crosses (the
  ship's rigging stays as its source sets it). Look along every way off a ship at eye level from both ends. `look <place> probe --all` lists what stands in a way
  under `ways` (before a build, by the way's width alone), each with the point to look at; the build's `streets`
  check (and so `draft check`) fails it.
- The blockers found when the check came in are owed (`newworld/places/ways_owed.jsonl`): reported, not failing,
  until the place's agent clears each (the row then goes: a row that names no blocker fails until deleted, and no
  row is added). `handover` passes only with none owed, or each with its reason (`why`).
- Move a blocker off as the unit it is: a tent with what is in it (its bedrolls, chests, rugs, lights, markers and
  floor platforms), a camp's fire with its spit, pot, seats and the stall that serves it, a stack with its pieces.
  Move them by the same shift, onto dry ground level enough for them, out of every other solid thing, as near as
  it can be to where it stood (or where the owner left it), and keep what the record says of it true (a cook still
  at her fire, the fire still among the tents); when the words cannot stay true, they follow (the consistency
  ladder). A world tree or rock in the way is cleared (`clear.jsonl`); never repaint or reshape the road to suit.
- A walk that a stack, a fire or a tent now fills is laid again round it, over clear ground, never through it; a
  walk to a door starts at the door's own arrival.
- One stepping through a door faces away from it: out of a house down its lane, into a room with the door behind.
  An arrival's `to_rot` heading lies within 60 degrees of the heading from the door it leads to toward its `to_pos`
  (`adds.away` sets an added door's so); where a lane bends just outside, turn it down the lane by hand. Draft check
  fails one that faces back at its door (`python -m tools.places.draft.arrivals [<place>]` lists them).
- A load door is linked to the walking mesh on its own side: the triangle holding its partner's arrival is the
  mesh's door triangle and the door's own navmesh door link, both written by the build; people path through a door
  only by that link. The `doors` check fails a door without it. A door raised or moved takes its room's walking mesh link and its arrival marker with it; `python -m tools.places reach` proves each stop is still reachable from the one before, never the eye.
- Ground on the walking mesh that nothing links to (no edge link, no door) is left as it is: nobody paths there,
  as nobody does on Skyrim's own unlinked ground. Nothing of the place stands on such ground: the `navmesh` check
  fails a stop, patrol point, marker, furniture or door arrival on it, and the fix is to move that thing onto the
  linked mesh or give its ground a way on.
- Entrances stay open like ways: a building's door and a tent's open end keep the ground before them clear for a
  walking width and a pace out (no other building, tent, stack or bedroll there), facing the walk they serve. The
  tool checks door ways; a tent's mouth is looked at, `look <place> at <tent> --eye` from the side it opens.
- After any move or turn of a unit, check its ends and members followed it: a way's end, a door's spur, a walking
  zone or a person's spot left where the unit stood (or carried off with it when it belongs elsewhere) is put back
  on what it serves; `look <place> probe --all` and the build's `doors` and `streets` checks say which.
- A way over a ship's rail, a jetty's end or a stair keeps the walk the source gives it (a jetty laid level with a
  ship's rail as the source moors it); where a source's own pieces stand at a way's edge (posts either side of a
  jetty), they are allowed on the path with that reason.

## A town's plan: ways in, streets, lanes and squares

A town, city or village is designed as a person arrives in it and walks it: each way in as a sequence of views from
300 m out to the heart, then the main street, the lanes to every house and the squares where people gather. The
method, the rules with their reasons and the evidence from Skyrim are in
[town-approaches](../../../docs/design/town-approaches.md); read it whole before laying or changing a town's ways.
It is designed by hand and by eye, a stretch at a time; the tools measure, check and show, they never choose a line.

1. **The idea and the image.** From the place record and its lore, write in `approaches.json` the one sentence a
   visitor should feel and understand on the way in (`idea`), the heart (`heart`, the centre the record implies), and
   the landmarks (`landmarks`: the one or two things a walker steers by, each by its refs). Draw the town's image on
   the plan (`python -m tools.places planview <place> [--working]`): its paths, edges, districts, nodes and landmarks.
2. **Every way in is a way.** Every world road that reaches the place (the studio's Ways in list and
   `placemap <place>`), every landing by water, every travel stop (the rootworm's drop-off, a boat stop) and the
   place's arrival (`arrival.json`: where the travel power and the map marker both land) is a row of `ways` in
   `approaches.json`: its kind, its route from 300 m out to its threshold, its threshold, its streets from the
   threshold to the heart in order, its landmark and the stations it is seen from.
3. **A storyboard per way.** Write each way's stations (300, 150, 60 and 20 m out, the threshold, the first view
   inside) as what is seen, what is hidden, what is revealed, what is heard and who is met at each, in the place's
   notes; then build to it. Make the strip and read it against the storyboard:
   `look <place> strip <way id>` (eye-height stills at each station, one sheet).
4. **The threshold.** Each way's threshold is a made thing of the place's own culture: an arch, a pair of carved
   posts with a lintel and the place's banners, a bridge's landing, a jetty's head; with room to stand, a light, and a
   guard where the town keeps one. A gate is a way through a wall: build one only where the record gives the place a
   wall, and then the wall runs from one natural barrier to the next (deep water, a steep bank, a building) so that
   nobody can walk round it, and `approaches.json` names the barrier each side reaches (the way's `wall`). A place
   with no wall gets no gate and no stretch of stockade standing for one; its way in is called a way, not a gate, and
   its arch or posts stand on footing off the road's bed with an opening the full width of the road. The main way's arrival (`arrival.json`) stands on the way just outside it,
   in sight of it and facing it, as Skyrim lands a traveller at the stables before the gate.
5. **The main street and the rest by level.** One main street from each road's threshold to the heart: the world's
   road where it runs through, carried on by a painted street (`kind` street, `style` street, 256 wide or more), lit
   at least every 30 m, its first services' signs facing it. A second street is narrower and lighter (192, `style`
   path). Lanes are 192, painted as paths, each serving several houses; a door's or an outlier's own walk is 128,
   painted as a path. Every street, lane and walk on the ground, every door's step and its yard, is grassless ground:
   the game grows grass and reeds from the ground's own texture at full density wherever a grass-bearing texture
   weighs anything above 0, and a blade leans out from where it grows, so the cure is the paint under the street:
   every grass-bearing texture is exactly 0 on every land vertex of every triangle a walk's corridor (its half width
   plus a grass blade's reach, `roadpatch.GRASS_REACH_M`, 1.06 m) or a trodden area (a yard or a square painted a
   grassless texture at half or more) touches (`walkclear.zero_vertices`), whatever lies or is brushed under it,
   its weight on the texture's grassless twin (the same look, no grass), then the ground; never a cleared plant. What stands low on the ground (a deck, a stair, a fire, a bedroll, a sap
   pool) gets the same paint under it from the `bare` stage (`place-grounds`, Bare ground). A road's way in
   (`approaches.json`, kind road) is kept clear of the world's plants by the `clearance` stage like a street, from its
   route through its threshold to the nearest street. The draft check's build check reads every vertex of those
   triangles, for every walk, way and trodden area, on the land the game loads (the place's land rows over the
   world file's paint) and fails on any grassy weight above 0 (`tools/places/draft/walkclear.py`), naming the walk
   and the texture that grows it. Judge it in a look with grass drawn as the game draws it (`strip`,
   which draws the grass the land grows) and on the walk (`place-walk`); a walk that runs out of texture slots beside a square takes the square's own
   texture (its `style` the land texture's key). Where two streets meet, make the
   junction deliberate (a widening, a lamp post, a sign). Lay a street a stretch at a time on the plan, then
   `look <place> probe --all` says what stands in it and `look <place> along <street> [--no-plants]` shows it.
6. **Keep the landmarks in sight.** From each way's stations the landmark is seen at eye height through the canopy:
   where a crown, a house or a rock hides it, clear or move that one thing, or move the street a little; never cut a
   clearing wider than the sightline needs.
7. **Nothing on the road.** No building stands on the world road's painted bed: move it off to front the road (by
   the least shift that clears the bed and the street's shoulder, then seat it and look); a rock on a city's road
   goes. Where the world's road runs on through the carried town, the town is never cut for it: the road comes up to
   the town's threshold and the town's streets take over. Paint the road out under the town's pieces with the place's
   own ground (`look <place> paint "<mud or the town's ground>" --polygon ...`, feathered at the threshold so the road
   runs up to the town rather than stopping short).
8. **Every porch on a walk.** A house whose porch faces a bank, a wall or the back of another building is turned or
   moved to face a street or lane; a cluster gets one lane with a small shared yard its porches face; a house
   standing alone keeps its own short walk. Door walks end on their street.
9. **Squares are places.** The heart, a market, a landing: each a `draft.squares` row {name, at, r, why}, on level
   ground (`look <place> land <x,y> <r> --level <z>` only where it is not), surfaced in the road's own material with
   a sharp edge (`look <place> paint "mud track" --polygon ... --softness 0.15`), cleared, and dressed at its edge
   facing in (stalls, benches, lamp posts), its middle open. Its namesake is in view from the street's mouth.
10. **Life on the way in is the world's.** The calm animals and critters a traveller meets round the arrival, at
   each threshold and along the roads near the place are laid by the world's ecology patch (`approach` row of
   `newworld/sources/ecology_patches.jsonl`, the skill `world-build`), at the surrounding country's own density carried in as Skyrim's villages carry theirs (Skyrim's counts the floor), from
   the place's arrival, its `approaches.json` ways and their routes, its walks and what it built; it keeps them off
   every walk, road and built thing and keeps hostiles away from the ways in. The place gives it true ways and an
   arrival and places no wildlife of its own there. A place's own critters are its dressing: a Hist's torchbugs, a
   sap pool's, insects over a garden or a pond inside it (`place-dressing`); the patch counts every critter the place
   set among its outdoor things and adds only what they leave short. The stage reads the place's arrival, ways,
   walks, ground and built things, so a place drafted, moved or given a new way in makes it stale when it lands, and
   the place's `wildlife` check fails every way in with no calm animal within Skyrim's 78 m until the lead runs
   `tools/newworld/rebuild.sh run --patch ecology-patch` in the main tree. A walk fault of no life at the arrival goes
   to that stage, never to a hand-placed spawner.

Enforced by the streets check: `tools/places/townplan.py` (no building on the world road's bed, and in a city no
rock; every road's way in met by a street; every porch within 300 units of a walk) and `tools/places/approach.py`
(`python -m tools.places approach <place>`: every way in designed, every arrival at a threshold facing in, streets
unbroken, wide and painted, the landmark in sight from the stations, lights, signs, guards, music and gates; the rules
A1 to A9 in town-approaches.md).

## Doors and fronts

What a player meets at each building, judged at eye height from the street (`look <place> at <building> --eye`)
and again in the game:

- **A yard and a path.** Every door has a trodden yard before it and a path to its street, both grassless (above).
  A door that opens into a reed bed or a bank has no way to it.
- **A way in reads open.** Nothing fills a threshold's mouth: no frame, cage, stall or lantern stand in it; the
  street beyond is seen from outside.
- **A house reads as a house.** Its body shows from the street: walls, a roof, a door in a wall, never a door in a
  slab or a shell sunk to its eaves.
- **No two neighbouring fronts the same.** Two houses in one view with the same front (frame, door, trough, jar) are
  varied by a swap, a turn, a porch or their dressing.
- **A door fills its doorway**: the leaf in its frame, judged as [place-doors](../place-doors/SKILL.md) says.
- **The way up shows.** A watch tower shows its stair or ladder and a platform to watch from; a dock its steps to
  the water; a deck its flight. A tower with no way up is not a tower: change it or call it what it is. A road that
  arrives under a raised deck or walk climbs onto it by a flight where the road meets the walk
  (`look <place> steps <deck> <a point on the road>`), clear of the bridges, trunks and rocks beside it, so the
  walker following the road ends on the walk and not among its posts. Where the ground meets a walkway's or deck's
  end a little below it, the end takes a short plank steps piece of the place's own kit (King of the Murkmire's
  `MurkmirePlatformStairs02`), laid on the walk's line with its top edge on the deck's edge and sunk in the ground
  until that edge meets the deck cleanly, read from both meshes' real triangles in a section along the walk
  (`look <place> place <base> <x,y,z> --rot <deg>`, then `move` by the gap); the ground is not regraded for it.
  Judge it from the road, from the side and from the deck.

## Edges, aprons and lanes

A street, lane or path is dressed along its edges as Skyrim's village and town streets are (the measures are in
[road-edges](../../../docs/design/road-edges.md)). Nothing stands or grows on the walking surface itself.

| | Skyrim's measure | what to lay by hand |
|---|---|---|
| the paint's edge | trodden 0.97 on the street, 0.04 to 0.13 one vertex (1.8 m) out; grass-bearing layers exactly 0 on 99.8% of road-core vertices, the nearest grass 3.7 m out (p5) | the path's own paint across its walked corridor (half width plus 1.06 m), then its own hand-over; grass-bearing textures exactly 0 on every triangle the corridor touches, their look kept by their grassless twins |
| plants at the edge | shrubs and ferns densest 0 to 2 m out (1.6 to 1.9 per 100 m²); trees from 0.5 m in a village | keep the world's plants beside the street; clear only what stands on it or across its walking width |
| pieces within 4 m, per 100 m of each side | boulders 2.5 to 8, rock piles 1 to 4, wood piles 0.5 to 4, barrels and sacks 1 to 2.4, benches 0.6 to 1.5, lamps 0.4 to 2.2, fences 9 to 15 only by fields | the place's own held pieces of these sorts, in twos and threes, never in a row at even spacing |
| a door's apron | the door 0.4 to 3 m from its street, on trodden ground; within 6 m 1 to 2 small clutter, a barrel or two, a wood pile, a bench or a lamp | paint to the step; two or more pieces against the wall either side of the door, clear of the door's swing and its walk |
| a lane between buildings | the street's paint wall to wall; the walls are its edges | barrels, crates, a wood pile or a planter against a wall, the lane's middle open |
| a junction | a signpost, 2 rock piles and a boulder within 15 m | a post and a stone at the corner, off both ways |
| a bridge's end | fences or rails, a lamp, rock piles and boulders within 12 m | a lamp post or a pair of posts at each end, stones at the abutment |

What the place has, it uses: the source's own clutter first, then held pieces of Black Marsh (the piece index, by
synonyms), never Nordic ones. Lay it a stretch at a time in the studio and look along the street at eye height
(`look <place> along <street>`).

Enforced by `draft check` step 14c (`tools/places/draft/edges.py`): each side of a street, lane or path on the
ground has a plant, rock or piece within 4 m of its edge at least every 30 m, and each outside door has two pieces
or more within 6 m. What a place owed when the row came in is listed in its `edges_owed.jsonl`: cure those
by hand and delete each row as it is cured; any other finding fails.

## The source's mesh is the place's

With `place.json` `wholesale.navmesh: "source"` (`place-site`), the build writes the source's own walking mesh
inside the footprint at the place's one transform and generates only round it and where the place was changed by
hand (`docs/design/place-studio.md`, Build, Navmesh). The walks carried with `draft wholesale --walks` and the
source's patrols run on it, so nothing is laid for them. Every stage of the mesh (Recast's cells, the stitch, the
carried cut, each cell's finish) is kept by the inputs it reads, so a rebuild re-makes only the cells a change reaches,
byte for byte what a full build makes. A hand change does this to it:

- **The owner's walking zones** (`walk.jsonl`: No walking here, Walk here, Join these) are authoritative, like hand
  placement: the build applies them on every rebuild; never route a street, patrol or arrival through a block zone,
  nor move or delete a zone.
- **Delete a source piece**: the build drops the triangles over its outline (grown by 64) and meshes that spot from
  what stands there now.
- **Move a piece or a unit**: its own triangles go with it when they meet the mesh round its new spot; else the
  build meshes it where it stands.
- **Add something** (a building, a flight, a deck): the build meshes its outline and joins it to the carried mesh.
  Give it a way to the walk it serves: a flight from its deck (`look steps <deck> <point>`), a ramp graded with
  `look land`, a short walkway; an added door's arrival on that way.
- **Brush the land** (a mound, a bank): carried ground vertices follow our ground; a triangle made steeper than 45
  degrees is meshed again (the build's `nav.seam.carried.steep` counts them).

A door's triangle is the carried one under its arrival; the build notes an arrival more than a step (64) from the
mesh.

## A room's walking mesh

Every room has one, as every Skyrim interior does: it is how its people, its guards and what hunts the player move.
A carried room keeps its source's while that still reaches every arrival and every bed, seat and work spot
(`place-rooms`, Carried rooms); else, and for every room furnished anew or grown from a kit, the build meshes it.
What a hand must keep true for it:

- One island: from each door's arrival to every bed, chair, workbench, container a person uses and quest spot, up
  every stair and ramp, through every inner door (each door on the mesh's edge with its door triangle).
- Round the furniture, never under it: a table or a bed moved after the mesh was made is meshed again by the build;
  a gap between two pieces narrower than a person (about 60 units) is closed or opened, never left as a trap.
- A Walk here zone through a doorway (a cage's, a gate's) runs from cut to cut of the blocks either side, never
  narrower than the opening, and meets the mesh beyond it along its whole width with a broad apron zone outside: a
  strip just a person wide is triangulated into edges narrower than a person where it joins. Measure the built mesh's
  narrowest edge on the way (`reach` names one under a body; the quest builder refuses a freed walk under 60).
- Over water in a flooded room, along its walks and not across its deep water unless the creatures there swim.
- Walked, not only built: `playwalk --rooms` and `in <room> walk door <thing>` from the way in to each end.

## Walks, patrols and spots

- Walks are the source's, carried as path rows; a walk to an added building is a spur from the nearest carried walk
  to its arrival (a `paths.jsonl` row the drafter adds, its points on the walked surface). Where the source's own mesh
  is unlinked patches and gives no walk, route each door's walk over the place's BUILT mesh (after a build), from the
  door's landing along the mesh's own portals, and key the row's `from` as the check keys the door (its `src`, else
  its id). A walk is painted onto the ground by its style. The build keeps grass off it by the world's own rule: a
  quadrant holding a vertex of the zero set stands on a grassless base (the engine grows a base texture's grass over
  its whole quadrant), every grass-bearing texture there is exactly 0 (any opacity above zero grows its grass at
  full density), its weight on its grassless twin where the quadrant keeps one, else on the grassless textures it
  keeps, so grass stands beyond the verge and none leans over the walk (`tools/newworld/world/groundtex.py`,
  `build.plan_paths`; the studio previews the walk's paint, `path_paint.js`). `trodden` paints nothing and is for a walk on a deck or a floor only.
- Patrols are the source's own marker chains, kept where they still run on our place; a chain across water or a
  pruned part is redrawn by hand along the walks (`people.jsonl` `patrol`, at least two points). A change of ground or
  of a building near a patrol (a cut, a mound, a raised house) can leave a point on a bank the mesh no longer covers:
  the built check names it and how far and which way the walkable mesh lies, and the point is moved onto it there.
- People's ways between their stops follow the walks: the paths and walks are preferred-path triangles on the built
  mesh; a house or tent the mesh runs through is closed by `houses_cut --fix` (walking zones); a way drawn by hand
  on a stop (`route`) is walked as a marker chain (`place-npcs`).
- Work stops and day spots stand on the mesh (`place-npcs`).

## Read it

After the build: `look <place> probe --mesh` (islands, doors and street points off the main network, by the build
check's own rule), `look <place> probe --mesh <a> <b>` (why two points do not join: the height step, the missing
strip, the pieces there), any view with `--mesh`, `look <place> playwalk`. `units <place> --joints` names every span
end that does not meet. Their distances are game units, written with their metres
([place-system](../place-system/SKILL.md), The working method).

## A failed check

A reach failure is read from `python -m tools.places reach <place> --from A --to B` (yes with the route, or no with where the mesh ends), never from a walker's report of a thing it could not find a way to (`place-walk`, "Reaching a thing").
Skyrim's pathing does not measure a strip's width against a body (it marks triangles too tight for large creatures
with their own flag instead), so `reach` answers yes along any joined mesh and names the narrowest strip on the way
when every way crosses one narrower than a body (41: the human walking capsule, radius 20.6 at Nord height). A strip's
width is read against the mesh's edges within a body's height (119.5) of it, so a loft or a roof's top over a floor
never narrows the floor; a strip named under a body is a real pinch on that floor, cured there. On hand-laid mesh, which runs to the walls, look there: Bethesda's own doorway meshes are that wide at 99 doors in 100.
Generated mesh stands a body's 32 back from every wall, so a narrow strip of it is a wider way on the ground.
Where two pieces of mesh meet at a point on one deck (a walkway's end on a platform), a walk-here zone (`walk.jsonl`,
kind `walk`, its outline at the deck's height) laid on the deck across the join, kept off any wall, house or bridge,
joins them a body wide; widen nothing else. A pinch that moves on along a walk as each zone is laid is the walk's own
width between its rails, and stays; a zone over a bridge's end or into a house sends the streets along or through it.

The build's `streets`, `doors`, `navmesh` and `people` checks list a walk or patrol point off the network, a door off
a path, an island. Full lists: `out/places/shards/<place_id>/check_failures/<check>.txt`; `python3 -m tools.places
check <place_id> --reach [person]` says what is cut off from what. Mend the cause: a flight or ramp missing to an
added thing, an arrival off its deck (put it on the deck), a moved unit whose ends no longer meet, a patrol point
over pruned ground. A street or patrol point's finding says what it is laid on. "Laid on a bank of N degrees: too
steep to walk" means re-lay the line onto the walkable mesh it names (so many units, which way), or, where the way
must climb that bank to serve its doors, grade its bed: `look <place> land <x,y> <x,y> [...] --grade --width <w>
--shoulder <s> [--ends <z0>,<z1>] --why "<why>"` lays a road's bed or a causeway along the course you choose by eye,
level across its width at an even grade end to end, its shoulders blended back to the ground as a cut's bank or a
fill's batter, so it reads as a road worn down a hill or a causeway built across a hollow. Never dab the round brush
along a line (each dab is a lump, and the mesh breaks on lumps); look along the graded bed from both ends and from
the side, and dress a raw cut bank sparingly with rock at its foot, never on the bed. "Laid N units above the ground" means the line's height is wrong, or it needs the deck or stair
it expects. "On the main walkable mesh, but reached from the point before by a climb or drop" means a step between
two points is too steep: add a point, or follow the slope. A finding seen to be right is accepted (`place-check`).

Enforced by the checks: every door on a path, every arrival clear and on ground or a deck, every walk and patrol
point on the main walked network, and the road and every walk clear of solid things and spots
(`draft check`; the build's `streets`, `doors`, `navmesh` and `people` checks).
