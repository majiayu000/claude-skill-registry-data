---
name: place-light
description: A place's light and fire - the source's lights kept with their fixtures, a room lit as Skyrim lights its kind (template, each light's strength, no more than six reaching a spot), light on what we add, rope lanterns hung from the Hist and its trees, a camp fire with its spit, pot, seats and stall; every glow from a fixture and every fixture lit. Use when a light, a lantern, a fire or a room's light is placed, judged or missing, including a lantern floating in the air.
---

# Light and fire

Stages: `lights`, `hang`. Part of step 9 of the place path ([place-system](../place-system/SKILL.md)); each stage runs on the place as it stands (`draft <stage> <place_id>`) and is then looked at; what the baseline carried from the source (its lights with fixtures, its lanterns) stays as it came.

## Lights

- A light belongs to its fixture: the nearest lantern, sconce, window or fire within 128 units in the source. It
  stands at its source offset and goes when the fixture goes; `draft check` fails a light more than 16 units off.
- What we add is lit as Skyrim lights it: an added forge carries LightForgeFire01 in its own frame (`draft check`
  fails an unlit added forge); an added smelter or alchemy lab carries none. A town's streets on a way in are lit as
  [town-approaches](../../../docs/design/town-approaches.md) says (a lamp post, brazier or lantern every 30 m at most,
  and at each threshold and junction); other added walks and steps at the rate the source lit its own, usually none.
  A thing a player comes for at night (a held captive's cage, a quest thing out of doors) stands within the light of
  a fixture of the place, lit from dusk as the place's own fires are.
- Every light source we add carries its light: a candle, chandelier, sconce, brazier, fire, forge, glowing crystal or
  anything else the measured pairing holds (`tools/places/light_pairs.json`: what Skyrim, its DLCs and our source mods
  place with a light beside it, that light and its offset in the thing's own frame). The `lights` stage, `look place`
  and the studio's Add things all add it, seated on the thing; `draft check` fails an added source without it. A thing
  that looks lit but was never placed lit takes the light of the measured thing of its class nearest its size, at the
  flame or glow its own mesh shows; one named an unlit variant, or not a source at all, gets none.
  A new source plugin is measured again (`ArgoniaPlacesBuild lightpairs`, then `python -m tools.places.light_pairs`)
  before its things are added.
- A sconce, torch holder, shelf, sign or banner hangs on a wall: in the studio Hang on a wall and a tap on the face
  (or tap a wall when adding one) puts its back on the wall's real face, turned to face out, seated on that wall.
- Every glow has a fixture in view and every fixture glows: a lit shell, a white streak on a post or a glow at a
  wall's foot with no lamp or fire is a light to move onto its fixture or take out.
- A light shaft (`FXAmbBeam*`, a sunbeam through mist) hangs as Skyrim hangs it: its origin is its bright top, at
  the opening or the canopy, and its faded foot reaches the ground (`probe` gives the foot's height over the ground:
  raise the shaft until it is 0). One sunk with its origin near the ground puts its bright core at eye level, a white
  glare with no source. The studio does not draw it (`look undrawn`): place it by the probe and judge it in the game.
- Daylight in a room comes through a window the player sees: a lit pane in the wall, with its window light; a room
  with no opening (a mud dome, a root cave) is lit by its fixtures alone.
- The mud hut's amber panes (`MudHutWindow01`, `MudHutWindow02`) carry a back-light map and glow by day as by night:
  use them small and sparingly, in a wall, never as a roof dome.
- A guard's torch is stock (`place-stock`).

## A room's light

A room is lit as Skyrim lights a room of its kind, by its fixtures alone, each light carried by a lamp, torch,
candle, chandelier or fire a player sees:

1. **The template.** The room's ambient, directional light and fog come from a lighting template of its kind
   (`place-rooms`, Cell settings): a lived-in cave takes the Ratway's (`Skyrim.esm:05C734`, ambient 34,31,19), dark
   between its lights. The template alone never brightens a room; a room that reads bright and flat in the game
   has too many or too strong lights, not a wrong template.
2. **Each light's strength.** Read every light the room carries, the source's among them: its base's radius
   (`out/places/catalogue/lights.jsonl`) and fade (the base's record). Skyrim's lived-in caves (the Ratway, the
   Ragged Flagon, Embershard Mine) light by torches and candles of radius 256 and fade 1.0, a hearth of 512. A
   whole-room light with no fixture or hung high over the floor (Whiterun's `WRFireLightNS`, radius 768, fade 3.0)
   is taken out, or swapped for its fixture's measured light (`light_pairs.json`: a horn-candle chandelier carries
   `FarmInteriorLight01`), one per fixture; a street candle's light (`SLightCandleStreet01`, fade 3.0) indoors
   becomes `DefaultCandleLight01NS`, an outdoor torch's `DefaultTorch01NS_Fast`.
3. **How many reach a spot.** No spot a player walks up to is reached by more than six lights, four of them
   casting shadows, as no spot of Skyrim's 63 measured interiors is; a cluster of candles carries the light of one
   or two of them, not one each. The draft check (15h, `interiors.lit_spots`) names each thing whose spot at eye
   height more lights reach.
4. **What a player comes for reads.** Each trader's stall, each work spot and each table has a fixture near it
   whose light falls on it; the dark lies between them.

Light is judged by the walker in the game; the studio's lit view is no judge of it.

## Hanging lanterns

A place's Hist and the trees within 15 m carry King of the Murkmire's rope lanterns (`DLC2DarkElfLantern05Rope`,
`04Rope`, self-lit), 1 to 5 per tree (`newworld/sources/dressing/kinds.json`), each on a hang point of the tree's
mesh, seated `on` the tree and switched by the tree's enable parent; a dead twin (enabled opposite to its parent)
carries none, since no one is left to hang them in the ending that shows it. Run `draft hang <place>` (dry run:
`python3 -m tools.places.draft.hang <place>`) after a tree is moved, turned or swapped. A lantern floating in the
air means its tree moved: `look probe` it, then `draft hang`. `draft check` fails a lantern not on a limb of its
tree. A source's own hanging lanterns come with the baseline.

A promised station, stall, pool or shrine is a promise-list row; it turns `built` with the refs placed here. A camp's
fire, its spit and pot, its seats and the stall beside it, and every stack, crate and rack of clutter, stand off the
world's road and the walks (`place-streets`, Walks first): beside the way, near enough that the cook works at her
fire and its light falls on the tents, never in it; moved, they move together with their lights. A
Hist's sap pool, its clutch and its lanterns go on the living tree's enable parent where the place has quest states,
so a dead ending takes them with the tree (`place-story`, Quest states). A sick Hist's pool is fouled: our
`ArgoniaHistSapPoolFoul` (black sap scummed yellow-green) at the amber pool's spot and scale, on the sick state's
parent, the amber pool on the healthy tree's.

## A camp fire

A fire is one set, laid and checked whole (`tools/places/draft/fires.py`):

- **The hearth.** A base that reads as a hearth: a ring of stones, the burner `ALPAFurnWoodBurner01`, the oven
  `ALPAFurnWoodBurner02`, or Bethesda's `Campfire01LandBurning` or `Campfire01Burning`, which carry their own rocks,
  logs and flame.
- **The flame in its hearth.** A flame stands only in its burner, hearth, ring or fixture, never against a bare wall
  and never under cloth (a banner, an awning) within its flame's height. A flame model carries an ember disc at its
  foot, and the disc lies in its hearth: on
  the burner's bowl or the oven's floor, never wider than the hearth and never floating over it. Take the flame's
  scale, place and height from the maker's own fires on the same hearth, measured from the built game files, never
  from a flame at scale 1. King of the Murkmire's: on a burner at 1.1, `FXfireWithEmbersLogs01` at 0.49 on the
  burner's origin, 45 units over it (at 1.2, 0.58 and 49); in an oven, the flame on the oven's floor inside its mouth
  (`FXfireWithEmbersLogs01` at 0.7, 51 units in front of the oven's origin and 77 over it), the wood stacked beside
  the oven, never in its mouth. On a ring with no flame of its own, the flame at its middle, its disc inside the stones.
- **Stands clear of it.** Every spot a person takes by a fire (a warm-hands or sitting marker, a watch's patrol
  point, a work or routine spot, a quest person's spot) stands 56 units (0.8 m) clear of the hearth's stones and
  logs, measured from its real triangles, never inside the ring; nearer, the game stands them in the fire
  (`fires.stand_faults`, in `draft check`).
- **The light and the embers.** The light at the flame's measured pair offset (`light_pairs.json`), the embers'
  sound at the flame. A fire pit's light or embers with nothing burning is no fire.
- **What cooks, the Skyrim way.** A pot hangs over its own fire, never beside one: Skyrim hangs it on its spit over a
  small fire in a ring of stones under the pot's bowl (CookingSpitSm01 over CookingStone01, `FXfireWithEmbersLight` at
  0.6, 24 over the stones, under the bowl of 37 of its pots), indoors and out, often beside the camp's big fire or a
  hall's fireplace; a fire spit stands over its camp fire. Ours is the same with the Argonian stand, whose own stones lie
  under the bowl: `fires.cook_fire` lays the stand and the pot on one origin, the spot where the cook stands (the pot's
  furniture marker is its origin, facing the bowl 46 ahead, entered from behind), and the small flame in the stones
  under the bowl with its light and embers. A cook's work stop is the pot itself (`at.ref`), so she stands at its
  marker and stirs. A pot with nothing burning under its bowl is wrong everywhere: stood by a burner, an oven or a
  camp fire, or with no fire at all.
- **Aboard a ship nothing burns, so nothing cooks.** No ship of Skyrim's cooks below deck (the Katariah, the Dainty
  Sload and the Red Wave have no pot; the Strident Squall's crew cook ashore at a camp fire). No flame, burner, camp
  fire, pot or spit of ours is laid in a ship's or a barge's rooms. A ship's cook works as Skyrim's cooks work at a
  kitchen table: she stands behind her table with its food, ladle and pot as dressing, at a `BrowseIdleMarker` facing
  the table (its idles IdleExamine and IdleStudy; Bethesda's choice at the kitchen tables of the Blue Palace, Understone
  Keep and the Thalmor Embassy, where it stands among the food), her work stop on that marker. A brazier on an open
  deck, for warmth, is a standing lamp and is allowed there.
- **Under it.** Bare ground (Bare ground, below), never deck planks: a fire on a deck stands on a clay or stone
  hearth piece.

`draft check` fails, in the grounds and in every room, a flame with no hearth base within 64 units, a flame on
planks with no hearth piece under it, a pot of ours with no flame of its own within 20 units of its bowl, a fire spit of
ours with no fire within 60 units, any fire, pot or spit of ours in a room aboard a ship or barge (by the room's name or source), a flame of ours whose ember bed, by both meshes' real triangles, reaches
past its hearth's outline (more than 8.5 of its points in a hundred: the maker's own put at most 5 past, spark quads)
or floats more than 6 units over the hearth's triangles under it (the maker's lie within 4), a fire with nothing
under it (its base more than 24 units over the ground or a deck), a camp fire's light or embers with no flame
beside it, and a standing lamp (a brazier) with a foot on nothing, by its real triangles. A lamp's own flame is
tested by the lamp's feet, not as a fire. A place's `cooks_owed.jsonl` lists the pots and fires its own agent
still owes to the Skyrim way: relay each with `fires.cook_fire` and strike its row; the check says a row whose pot is
relaid.
