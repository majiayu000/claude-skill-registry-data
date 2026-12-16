---
name: place-signs
description: The signs and banners that say whose a place, a locale or a single thing is - the palette (found by the piece index), who gets one and where, hung as Skyrim hangs them, what the crosshair shows, the owed list. Use when a sign or banner is chosen, hung, swapped, judged or reported missing or not ours.
---

# Banners and signs

Part of step 9 of the place path ([place-system](../place-system/SKILL.md)); a new banner is made by `banner-make`.

## Banners and signs

Whose a place, a hall or a quarter is, and whether it shows at all, is the design's call (`place-design`, Who
runs it); this section hangs what the call gives.

Signs and banners say who runs a ground and what a door offers. Every piece is hung only for what it was made for:
its palette row's `made_for`, shown in the piece index, says whose it is (one faction, one trade, one kind of house,
or any household). A faction's banner is never a place's general dressing, and a trade's sign never marks another
trade.

- **The faction that runs the place** (the place record's holder, or its `state` influence: the Xeech-Leel at
  Helstrom, the Archwardens at a fort they garrison) flies its banner on the ways in, flanking each gate and on the
  road out, at its seat of power and at the place's civic buildings (a council house, a levy's or guard's post, a
  jail, a keep). A place's guard or levy is its ruler's and flies its ruler's banner; it has none of its own. A small
  ground wholly its holder's (an outpost, a camp, a fort) may fly it anywhere in it, as Skyrim's war camps do at
  their tents.
- **Another faction** hangs its banner on its own hall, post, ship, camp or stall: a room the place's influences give
  it (`hall`), or one whose design row names it as theirs. Where several factions share a place, each area flies
  whoever runs it.
- **A trade's sign** (a woven disc, a trade banner, a board) hangs within 10 m of the door or stall of that trade,
  facing the street: a lodge's mark where someone lets a bed or a mat, an inn board on an inn. Each trader, smith, inn
  and healer by a way's street has one (town-approaches.md; the approach check's A6).
- **No town has a mark of its own**: no disc or banner is hung as "the town's" or "the place's". A state's banner is a
  faction's banner, and a tribe that runs a place flies its own weave as its banner (the Veesa-Teeleel's).
- **A banner carried from a mod** stands for that mod's world, so in general it is replaced by our own version: the
  same held model with our cloth carrying the mark of whoever it hangs for, made by `banner-make` (the Xanmeer banners
  of a xanmeer the Xeech-Leel sit in carry the Xeech-Leel's mark).

Within that, where, which and how many is decided case by case from the record, its people and its stories. Skyrim's
measure is a guide, never a quota (Skyrim.esm, a hold's banner): on the road out 0 to 6 (Whiterun 6, Riften 4);
outside the ruler's hall 0 to 6 a door, 2 at most halls; inside it 2 (Morthal, Dawnstar) to about 55 (Dragonsreach);
a barracks, jail or guard post 1 to 5; the street 0 to 12 (Solitude), none at Windhelm and Markarth; shops, homes and
inns none. A fort flies 0 to 2 at its gate or keep door, 1 to 4 high on its walls and towers, most inside its keep,
none in its yard; a war camp 3 at its tents. A guild or temple flies its own banner on its own hall only (Jorrvaskr,
the Temple of Mara, the Thieves Guild's cistern).

`python -m tools.places owners <place>` prints every hung piece not tied to its owner, and `--list` what each one is
tied to; the place's built check `owners` fails an untied one (a finding owed since the check landed is a row of
the place's `owners_owed.jsonl`; cure it and delete the row in the same commit as the cure). A new owner the records need a banner for (a state, an order, a
company) gets one made by the skill `banner-make`; a piece is never taken over for another owner.

Street name signs are a choice the design makes from what the place should feel like: an ordered city (Gideon,
Archon) may name its streets on posts; an organic, mysterious one (Helstrom) has none, and a walker finds his way by
landmarks, the trades' signs and the local map's door markers, as in Skyrim's cities. No written guide to a place is
hung or handed out. Junction signposts on the world's roads stand whatever the place.

**Finding them.** `python -m tools.places search palette [--kind K]` lists every piece by kind with what it shows;
`search query "<plain words>"` finds one ("smith sign", "inn sign", "Dunmer shop banner", "Argonian sign", "woven
hanging", "faction banner"), and `--kind sign` keeps a query to signs and banners. The palette's records are
`newworld/sources/art/sign-palette.json` and `faction-banners.json`.

**What the crosshair shows.** Every banner and sign hung in a place names what it stands for when the player looks
at it, with no "Activate", as a road sign's board names its town: a faction's banner "Banner of <the faction>"
("Banner of the Xeech-Leel"), a trade's banner or sign its trade ("General trader", "Hunter and trapper"), any other
palette piece its row's `shown_name` ("Weaving of the Veesa-Teeleel", "Xanmeer banner"). A household's
hanging that is no sign (a chime, a totem, bunting, a feathered basket) is marked `dressing` and shows nothing. The
build writes each banner and sign as a named activator with no script (`own_bases.py` `shown_name`; a held piece over
its own model and painted cloth, `NAMED`; the writer's `modelactivator`), the same model and collision as the static
it was, and the walking mesh treats it as that static. The crosshair shows the name alone, with no key and no verb,
since activating a sign does nothing: our SKSE plugin `ArgoniaSignNames` sends the engine's text-only crosshair line
for any activator of the places plugin whose model is in its list (`skse/ArgoniaSignNames/core/signnames.h`: our sign
and banner folders, then each held piece's model). A palette row added without its `shown_name` or `dressing`, or a
model missing from that list, fails `tools/tests/test_sign_names.py`, and a hung one fails the place's `owners`
check (`python -m tools.places owners <place>`). A change to the list is built into the plugin at the next play-machine
update (`infra/gpu-box/skse_build.sh`). Place the palette's piece; the name comes with it.

**The kinds, what each is, and what it tends to say to a player.**

- *Faction banner* (`ArgoniaBanner<Faction>`, ours): a faction's emblem dyed into cloth. Says this ground, hall, camp
  or ship is the faction's. Its index row gives whose it is (`made_for`) and where the faction's story puts it; the
  Xeech-Leel's is the state's. A faction's
  nature is in its story line: the Eelskins and the Chainbreakers are secret and their banner is a scratched mark
  that is found close to; a banner in the open tells the player what the story may want kept hidden. The
  Toh-Reel-Ka and the Shadowscales have no banner.
- *Argonian trade mark on the woven disc*: Mud Mother Grove's round woven disc on a stick frame, a trade's mark
  painted on its weave. A native sign at the door or stall of its trade: here is the smith, the sap seller, the lodge.
  Only the six made discs (`ArgoniaSignDisc<Trade>`) are hung; the held disc with its own spiral
  (`ArgonianLakeHouse.esl:000010`) stands for no trade and is never placed.
- *Trade banner*: a hanging in leather, reed mat, crocodile hide or snakeskin carrying a trade's emblem. Says the
  same as the disc in a heavier, more public way; a market or a busy wharf reads it from further off.
- *Argonian hangings*: the totem, bone chimes and drum of Mud Mother Grove, King of the
  Murkmire's second Saxhleel tapestry, bunting and feathered baskets, the Xanmeer banners of Murkmire and Cipactli.
  Dressing: a household's or a festival's, or the old ruins' own; not a trade and not a place's mark. The clawed hide
  banner and the black-and-gold Saxhleel tapestry are not among them: each has the one meaning below.

**Signs of ours with one meaning.** Each is used for that and for nothing else; a place that needs another meaning
takes another piece from the palette.

| Sign | What it means | Where it hangs | Never used for |
|---|---|---|---|
| Clawed hide banner (`ArgonianLakeHouse.esl:00003F`, Mud Mother Grove's dark hide with a pale claw foot; hung by `signhang --kind flat --rod`: banner, rod, two ties) | The hunters' and trappers' trade: a shop or stall that sells hides, game, snares and feathers (a worker with the trader-hunter service). Shows "Hunter and trapper". | Beside the door or stall of that trade, upright on its rod at its own scale, clear of the wall, where a walker meets it first. | An elders' house, wardens, a way in, a weir, a faction, a test rig. |
| Black-and-gold Saxhleel tapestry (`King of the Murkmire.esp:0157EC`) | The Veesa-Teeleel's weaving: the banner of that tribe where it runs the place (its towns, wardens' posts and weirs). Shows "Weaving of the Veesa-Teeleel". | Where the tribe runs the ground, as a faction's banner hangs (ways in, the wardens' post). | Any other tribe's or household's place. |
- *Dunmer shop banner*: Journey to Baan Malur's Morrowind-style cloth banners (smith, cornerclub, clothier,
  bookseller, alchemist, goods, pawn, welcome, danger, Telvanni), and Raven Rock's two trade banners. A Dunmer
  hall's way of naming a trade: cloth on the wall beside the door.
- *Board sign*: a painted board on a bracket or post, the Imperial and Nordic timber way: the game's trade boards,
  Jokerine's magic board, Dawn of Skyrim's bookshop board, Project AHO's four unlettered boards (cauldron, anvil,
  stag and arrows, quill), and the Topal Bay Company's ship on a blank board.
- *Embroidered banner*: Incaendo's cross-stitch banners, unmarked: a Nordic or Imperial hall's colours. Not
  Argonian cloth: only a foreign-run hall hangs one.

What a piece means is part of the call. The tankard-and-loaf inn board is the one sign a player reads at once as an
inn, so an inn or eating house hangs it, its disc beside it if wanted; an Argonian marker is the disc or a hide or
reed banner; Imperial and Nordic timber places
take boards; a Dunmer hall takes cloth banners. A foreign-run shop in a marsh town may rightly hang its own foreign
sign. A board lettered in English, or naming one Skyrim inn, reads as Skyrim and is passed over.

**Two ways to use them.** A swap: a source's banner or sign that says the wrong thing for our place (another power's
banner, a Nordic shop board) is swapped in place for one that says the right thing, keeping its spot
(`look <place> swap <piece> <key>`, `place-adapt`), or deleted where the place needs nothing there. A banner carried
from a mod is replaced like for like by our own version of it: the same held model with our cloth, exactly where the
carried one hangs, at its position, turn and scale (`swap` keeps them), never moved or rehung; none is added where
the source had none unless the owners rule needs one. Every one of a held banner the palette replaces is swapped,
in every room: the draft check names any left in a place that hangs its palette banner. Every banner a place hangs,
outdoors and in every room, is a palette piece or a source's banner looked at and kept: one that says nothing of
another power (Skyrim's plain dyed cloths) is listed in `newworld/sources/art/banners-kept.jsonl` with what was seen;
any other is swapped for the palette piece of whoever runs its spot. The draft check fails a banner that is neither
(`signhang.banner_unlisted`). A piece placed fresh: added where the place, a locale or a
thing needs to be known for what it is. A faction's banners go on, at, by or flanking the building it runs, wherever
a walker on the approach to its door sees them whole and reads the building as theirs: never on a face turned from
the approach, through a wall or rock, or across the doorway a person walks through. A door's mouth or porch mesh is
not that doorway: a banner on the mouth's front beside the door is where it belongs.

**For reference, a comparator.** `python -m tools.places search signs-count <source-bundle> [--space S]` counts a
held place's placed signs and banners by kind and space from its references (Riverwood, Whiterun, Raven Rock, a
camp; any `src.*` bundle). It shows how one comparable place did it; it is a reference, never a number to meet.

**Practical facts.**
- A disc's picture is upright when its model +Y points up: the disc lies flat in its model, so turned up by hand
  with a pitch of +90 degrees its +Y points down and the picture hangs upside down (the spiral's stem at the top).
  `signhang` turns it right; a disc turned by hand is checked with `xform.matrix(pos, rot)` applied to (0, 1, 0)
  coming out as +Z, and looked at.
- A held piece whose body the game drops at cell load (a woven disc, a jar of eggs, a hanging meat) is placed as its
  still copy, `argonia/still/<held path>` (tools/newart/still.py, listed in `newworld/sources/own/still_models.json`),
  made from the held model on every update. The held model stays staged, as every installed file does, and
  `python -m tools.newart.still build` names `restage <row>` for a listed model the disk lacks, which is cured by
  `infra/gpu-box/stack.py stage --again <row>`.
- A banner hangs plumb as the game draws it. A skinned banner (Incaendo's model and the hide banner `00GV_Banner01`
  are both Skyrim's `GenericBannerRed01`, posed by its bones) hangs plumb with no X or Y turn, as Bethesda places
  it; its stored bind pose leans 27 degrees, and the studio draws that bind pose, so in the studio it leans though
  the game hangs it straight. A record tilt that straightens it in the studio leans it 27 degrees in the game,
  through its post. Any other banner model carries its own lean at rest, measured from its mesh and taken out (a
  Morrowind shop banner, the Whiterun hall banner model, is turned 37 degrees). `--lean` sets another.
- A banner hangs clear of the post or wall it hangs by and of everything else, through its whole sway. How far it
  sways is read from its model's own animation (`signhang.swing_of`): Skyrim's GenericBannerRed01 and every banner
  made from it key each bone to one pose, so it hangs still and its rest pose is all it ever covers; an unskinned
  swaying cloth (an MSTT) swings about 39 degrees either way about its top edge; a cloth whose animation cannot be read
  is taken to swing its full length any way from its top. Its lowest reach stays over the ground, and its sheet passes
  through no wall, roof, stall or brazier beside it. `python -m tools.places signhang rehang <place> [--only <ids>]`
  hangs again plumb, as one agent edit, a banner that hangs by a wall or post of its own; a banner carried by its own
  rod or beam is hung again whole by `signhang --kind flat --rod` or `--kind banner`, never pushed off its rod.
- Every sign is fixed to something by its real triangles, never by a box: a beam's inner end let into the wall or
  post, a rod let into the post's face, the cloth's top band resting on the rod's front, the ties over the rod and the
  cloth, the discs on their ties, a sign's own post sunk in the ground, standing 24 clear of the building beside it
  with what hangs from it (never a post in a wall, nor discs pressed flat against one). A disc or board hung on a wall
  lies wholly inside the wall's face, its whole rim over the wall's real triangles; a curved or short wall that cannot
  hold it, and a place where no wall or post is within reach, takes a post of ours from the palette, sunk, beside the
  door. A blade sign out over the street keeps its
  lowest edge 1.9 m over the ground under it. `draft check` reads all of it from the meshes (`signhang.sign_faults`),
  outside and in every room that holds a sign or banner of ours (a room's walls and floor are its surfaces; the
  source's own hangings in it are its maker's and are not judged; a wall-sized static its maker filed as clutter, as a
  ship's partition wall, is a wall like any other):
  a set whose pieces do not meet, a set touching nothing ("not fixed" within 30 units, "in the air" beyond), a
  set held up by anything but its mount (a beam or arm with neither end let into a post, beam or wall; a rod across a
  pole's top meeting no pole; a disc or board touching the post in place of the bar: `signhang.mount_faults`), a
  blade sign under a walker's head, and a cloth into the ground or through a solid each fail; a banner's cloth
  resting on the pedestal, wall or stand it is mounted on is right, and a set carried from its source, or standing
  where the piece it replaced stood, hangs as the source hung it. A finding waiting on a call outside the place is
  owed in its `signs_owed.jsonl` with why.
- A flat hanging's rod is a hand longer than its cloth is wide (`signhang` scales the rod to fit), so the ties go over
  the rod and not past its ends.
- A place's banners are one family of cloth (all hide, all woven reed, all one faction's dyed cloth), and a crest
  that reads near-black or mostly see-through at a distance (Incaendo's 01, 03, 05 and 11) is not used.
- Every sign and banner is hung by its mount, by `python -m tools.places signhang <place> <key> --kind
  disc|banner|flat|walldisc [--rod] --on <post or wall> --at x,y,z --facing deg --tag <T> --why "<why>" --out
  ops.json`, then `look <place> op ops.json`, looked at and committed. `--on` names the piece it hangs from; `--at`
  is a point on that piece's surface (x, y) and the height of the beam's top (z), about 2.9 m over the ground so the
  lowest edge clears a head (flat and walldisc: the heights below); `--facing` is the
  heading out from the wall (0 north, 90 east). It reads the real triangles of the post or wall and writes every
  piece of the hanging as rows named `<place>.SIGN<T><PART>`:
  - `disc`: the woven disc hangs from a short beam let 3 cm into the post. Two discs hang back to back, 12 cm under
    the beam's outer end, on two ties, with a bone chime under the inner end. The beam reaches out from the
    building toward the street, and the faces look along it, to the walkers coming either way.
  - `banner`: a trade banner hangs as a blade sign, its top on a rod tied under the same beam. It is turned
    upright and its face looks along the street.
  - `flat`: a faction banner or a hanging is turned upright and laid on a wall, its back on the wall's face and its
    top at z. With `--rod` it hangs from a rod let into the wall or into a post's front face, its top on the rod's
    middle at z, its back on the rod's front, and two ties go over the rod at its top corners. A trade banner hung this
    way is the shop's sign where the eave is too low for a beam: on the face of the post beside the door that the
    way in looks at, scaled so its foot is at about waist to chest height.
  - `walldisc`: the woven disc is laid flat on a wall or a post, its painted face out and its picture upright, its
    centre at z (about 1.6 m up), 71 cm across by default. Use it under a low eave, beside the door the walk comes to.
  To find `--at`, cast along the wall's outward line beside the door, off the door's line and the walk; `--facing` is
  the heading the door itself looks out on, so the sign hangs on the door's own wall. A disc's faces look along its
  beam, so the beam reaches across the walker's line for the walker to see a face. Where the post is shorter than
  the beam's height (a stall's corner post ends under its canopy), the sign stands on a pole of its own beside the
  stall or door (`CypressStockadeWoodbeam04` upright) and hangs from that. A hanging is never copied by offsets from
  another one: `signhang` reads this post's triangles, and the set is looked at from the walking side.
- A building rescaled or moved whole leaves the signs on its walls where they were: hang each again by `signhang` on
  the building as it now stands, and read the sign faults after.
- A sign on its own post (a board sign's post and arm) stands beside the door with its upright by the building
  and its arm projecting out toward the street, the board hanging from the arm's outer end, its face square to the
  building's wall so a walker along the street sees it. It is held at its own scale: a board sign is the size of Skyrim's (the Bannered Mare's board,
  75 by 100 units, scale 1), never scaled up to read farther.
- A sign is judged as a walker meets it, in three steps, in this order. The view: stand on the street's centre line
  20 m off, where a walker first has the door in sight, and clear what stands on the line between (a lamp post
  moved aside, a world tree cleared as a clear row). The place: the sign as the game hangs it (above), with nothing
  in front of it and a lamp whose light falls on the face the walker sees, its lantern beside the board, never in
  front. The size: the held piece's own scale, measured against Skyrim's sign at the same distance. At 20 m a sign
  reads as a sign at a door; its picture reads as the walker comes closer.
- Every shop and hall carries, beside its sign, the largest true thing of its trade at its door, judged the same way
  (a rack of smoked fish, nets on their frame, a hide on its frame, a pot rack or kiln, a nest mound, a boat drawn
  up): a small thing (a pot, an egg basket, a jar) does not say a trade from the street. A thing Skyrim builds of
  parts is laid whole, as Bethesda lays it (a log on its sawhorse, a hide on its frame): read the part's own mesh
  before choosing it, since a cut log alone is a plank on the ground. It stands where the walker on the approach sees
  it whole, in front of the porch, never behind the entrance's walls (`look <place> at <piece> --eye --stand=x,y`
  from the approach).
- A hung sign's model is a fixed body: a model with loose physics is dropped by the game at cell load and lies on the
  ground. Choose a fixed piece, and see it hanging in the game on the walk (`place-walk`).
