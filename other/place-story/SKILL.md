---
name: place-story
description: What the stories need of a place - first spots for every quest thing and quest person at the place, things a story needs placed by hand (a sealed jar, a locked chest, a map marker), each quest state of the place (a sick Hist, a dead Hist ending) built and shown in the studio, and the needs judgement and sight test that prove a player would recognise each. Use in every place draft, when a quest placement at a place changes, and when a quest thing has no spot.
---

# Quest things and the stories' needs

Step 8 of the place path ([place-system](../place-system/SKILL.md)). Stages: `quests`, `add`.

Every quest thing and person at the place stands where a player finds it and recognises it: placed by hand, then
sight-tested at eye level from where the player comes (`look <place> at <spot> --stand x,y`: the eye at that point).

## Quest things get first spots

Every quest placement at the place gets a first spot without being asked: the `quests` stage
(`python3 -m tools.places draft quests <place_id>`, or `quest-draft <place_id>`) drafts a row in
`quests.jsonl` from the placement's words on the place's rows and walking mesh. The owner's rows (no `drafted`) are
never changed. Read its `unresolved` list and look at each spot (`look at <spot id>`); move a first spot by hand onto
the thing the words name (a guard at the fire, the key holder at the door) and commit it.

A spot is chosen on open floor:

- a quest person stands on the walking mesh (`python -m tools.places reach <place> --from <the way in> --to x,y,z`
  answers yes), with nothing of a piece within a body of them: never inside a crate, a table, a bench or a wall
  however low, and a body's width (50) and a step from every other person's spot, so two people who stand together
  stand side by side, never in one another;
- a quest person the player talks to is talked to from a body's width away at least, as Skyrim's are (across a counter
  about 105 units from the keeper's lean spot, 90 at the least; at a market stall 155 to 190; no game setting fixes
  the talk camera's distance): no counter lean marker without its counter, and no crate, rail or wall that walks the
  player up into them;
- a quest thing rests on the surface it names (a crate's top, a shelf, the floor) within that surface's footprint;
- an outside quest thing stands on bare ground: the land's grass grows through a crate or a jar to cover its top, so
  the places build paints every land vertex within 64 units of an outside quest thing's spot grassless (the walk-clear
  zero set, `tools/places/draft/walkclear.py` quest_things), and `draft check`'s walk-clear row fails a quest thing
  whose ground still grows grass; a spot moved after the last build is built again before hand-over. Then look at it
  from standing height where the player comes (`look <place> at <spot> --stand x,y`): its top in plain view, no
  grass, reed or plant ref over it (a plant ref over it is cleared as `place-site` clears the world's plants).

Judge each spot as a player who comes by the way the quest sends him: he sees the thing from there at eye height,
walks to it and gets its prompt; nothing hides it (reeds, a wall, a crowd of pieces) and nothing stands between
(`look <place> at <spot> --stand x,y` from the way in). A quest thing with no spot after the stage matches nothing
in the place: give the place the thing the words describe, or fix the words. The place's draft check fails two quest
people's spots within a body's width of each other, and the quest check's placecheck fails a quest person whose body
meets a piece's own triangles or another person.

In the studio every quest thing and quest person is drawn on the Quests layer whatever the quest state (faint where
the state shown has it out of the world), labelled in plain words with what it is for. The owner moves one by tapping it
and dragging it, or Place and a tap on the ground, and turns it with Turn left and Turn right: each is a `quest.edit`
of its row in `quests.jsonl`, the one spot the quest builder reads, applied by finalise; an agent moves one the same
way in the look session (`look <place> op` with a `quest.edit`), never by editing a copy of the spot.

A quest person who lives in the place is cast as the place's person in that role: one person
(`place-people`).

## Who sees what: hostiles and hidden things

A friendly place stays friendly, and what its people could see and would act on, they would have dealt with. Two
rules follow, one for everything and one only where the story's own logic calls for it. Both are judged against the
place's **friendly stops**: every bed, work spot, day spot and wander centre of its people, its quest people who are
not hostile, its outdoor doors, its landing and travel arrival, its map marker.

**Distance, for every hostile and every hidden thing.** A hostile (a quest's creature or foe, a camp of enemies, a
beast the story or the world puts by the place) stands at least **75 m** from every friendly stop of a city or town
and **60 m** from those of a village, outpost, camp or farm. A hostile in water stands in open water at least 30 m
off, never at a dock, landing, jetty or work spot. The distance puts the fight well away from the place's people and from the player as he arrives. Skyrim's measure is in `docs/research/skyrim/town-life.md`, sections 8 and 9.

**Out of sight, only where seeing it would change what the place's people do.** Ask of each thing: if the people
here could see this from where they sleep and work, what would they do? Where the answer is "go and look, find what
it holds, fight or report whoever is there", it must be unseen from every stop: land, a bank, a building, a rock or
a fallen trunk between, at any distance it could be made out. That is so for:

- a thing the story needs unfound: a hide, a cache, a body, a note the place's people do not know of;
- people who are the place's enemies or who are there in secret: a band's camp, sap-takers at a tree, a watcher.

Where the answer is "nothing: it is part of the marsh", sight does not matter and only the distance applies.
Mudcrabs on a far bank, crocodiles along a creek, a beast's lair across the water: the people know they are there
and stay clear, as they would in life. Say which answer applies in the plan's `hostiles` row,
`{id, what, where, unseen, reasoning}`, where `id` is the thing's id as the spacing check prints it (the quest row's
id, or the world ecology row's). By default a hidden thing and a hostile person must be unseen and a creature or a
beast need not; `unseen: true` or `false` overrides the default, with the reason in `reasoning`. The spacing check
tests sight for what must be unseen alone and prints, for each thing, which rule applied and why.

- The rule applies to everything at the place, whoever placed it: a hostile or hidden thing the owner's own hand put
  inside the distance is moved to meet it, the least distance that does, and the hand-over says what moved.
- A thing the story needs unfound stands on ground the player can walk to and recognise, and never under it.
- What a quest stage brings to the place (an attack, a hostile switched on by the stage, a thing found inside the place) is off until that stage (quests-on-a-world §4: `enabled: false`, switched on by the stage's result). A thing such a
  stage brings may stand among the place's people; a hostile it switches on stands at that distance all the same, since it
  fights whoever is near when it comes (`python3 -m tools.questform.worldcheck`); everything there from the start obeys
  the rule.
- A hostile place (its record's disposition is `hostile`: a bandit camp, a hired guards' camp, a place whose
  own people attack) has its quest hostiles and what they guard among its people, as Skyrim's bandit camps do;
  `spacing` reads the disposition and judges there only its hidden things and the world's beasts. Its `hostiles`
  row says person by person who each of its people is to the hostiles (hired, captive, follower) and whether each
  fights the player, and the place's people and the quest's hostiles stand on one side in the game.
- A hostile group and what it guards move as one: the group's spot is chosen first by the rules above; inside it,
  sneak-past distances and cover follow `story/design/owner-bar.md` (a sneak way is truly possible: guards few and
  far enough from the thing, cover between).

Before placing any such spot, reason it out in words and write the reasoning into the plan's `hostiles` row
(`place-plan`, draft.plan): who lives here, where they stand and work through the day, what they can see from there,
and what they would do about what they saw, person by person. A spot that fails that reading moves: further along
the water, behind a bank, into the reeds beyond the next bend. Then place it, sight-test what must be unseen from
the nearest stops (`look <place> at <spot> --stand <stop x,y>`), and run `python -m tools.places spacing <place_id>`
(`place-check`): it lists any hostile or hidden spot nearer than the distance, and any unseen row in sight of a
stop, and by how much.

## A Hist's scar and its deed

A tree with a `communion` row in `newworld/sources/magic/magic.json` gets, beside its sap pool, the scar the power is
learnt at: the scar activator of ours on the trunk at hand height, facing the way the player comes, a trigger round
the tree for the whisper, and the glow at the scar (`communion_rules.learning`). Its deed's things and site (the
row's `deed` and `things`: an egg-stone, a basket, a raft, a camp) get spots as every quest thing does, where the
deed says, off the place's own ground. A place in `communion_rules.no_communion` gets no scar.

## A thing a story needs, placed by hand

A `draft.add` row: `space` (a room) or none (outside), `need` (the need's seq), `name` where the player must read
it (a container), `tier`, `why`; owner, lock, key and contents are a stock row (`place-stock`). Choose a base the source or the marsh's mods contain that reads as the thing. A thing shown by several pieces (moss hung from a walk, a
heap of offal stones) stands at the spot its words name, laid as `place-adapt` lays loose things.
Point the need's `rests` at it. Outside, it stands on ground that carries its whole footprint; the tools move one
that does not, and `draft check` fails one with no ground under part of it. A thing set on another gives that row's id in `on` with `dz`. A map marker a story mentions is a row on `Skyrim.esm:000010` with `map_marker` (the name the map
shows).

A faction's hall, camp, ship or hidden room that a story mentions may be told to the player by its banner, or left untold by having none, as the story wants it known (`place-signs`, Banners and signs).

## Hooks of who runs it

The place's `the_state` entries carry the Xeech-Leel's and the Toh-Reel-Ka's hooks there (place-design, The state
here). Where the design's call shows hooks (place-design, Who runs it), a few of the place's hooks come from the people of
the bodies that run it: an errand an officer cannot be seen to run, a warden's trouble at the hall, a rival body's scheme against
it, a critic's grievance. They are written now as hooks, for when the place's minor quests are written: one or two
sentences each in the record's `hooks` note (place-research, Change a record narrowly), naming the office and the
hall, never a quest, a stage or a new tie to the main quest. Nothing is built for them now; `quest-write` takes a
minor quest's premise from them later (A new premise). A place whose stories the owner has parked keeps its hooks
as parked drafts, never a promise.

## Needs and the sight test

1. `python3 -m tools.places needs open <place_id>` lists the needs not yet judged. Judge each from the player's
   side only, by the test of story-line "What each quest needs of its places" (how the player will know it): met
   when it is in the place files and passes that test. A building that could serve is not met: say what narrow addition (a name, a lock, a thing, a person's spot) closes the gap.
2. `python3 -m tools.places sight <place_id>` prepares what a player sees at each need's spot; one fresh `reader`
   says what each spot is before being shown the needs; record each need's result with
   `python3 -m tools.places needs sight <place_id> <seq> --result recognised|"not recognised" --said "<the reader's words>"`.
3. `python3 -m tools.places needs check <place_id>` passes.

## Quest states

A quest that changes the place (a sick Hist, a dead Hist ending, a person moved or switched off) gives the place a
state, and each state is built with the place: `newworld/places/<place_id>/states.jsonl` (`tools/places/states.py`),
one row per state, exactly one `default` (the game's start):

`{id, name, default?, set_by: {quest, stage | ending(s), flag}, parents: {<enable parent ref>: true|false}, hide: [people or quest refs switched off], moves: {<id>: [x, y, z]}, key: [refs], why}`

A village whose Hist falls sick during the main quest has its sick state set by that stage and a row in `story/data/sick-hist-schedule.jsonl`. A line that speaks of that village's sick Hist (a hearing, rumour, talk or journal line) is a row in `story/data/sick-hist-lines.jsonl` with the stage it speaks from, and it is only said from that stage on; the tree is built sick from that stage or earlier, and `python3 -m tools.places.sick_hist` passes.

1. The promise list's `[state]` sentences say which states the quests need, and the quest record
   says what each does to the people and their talk: who leaves, dies or arrives, what opens or closes. The quest record says what sets each.
2. Show a state by enable parents, as the game does: the source's own living/dead parent where it has one (King of
   the Murkmire's villages carry one), else a marker added as the parent. Each ref of the state carries
   `enable_parent` `{ref, flags}`: `"0"` shows with the parent, `SetEnableStateToOppositeOfParent` shows without it.
   Only a parent some state lists in `parents` is built: any other parent a ref carries from its source (a Civil War
   garrison switch, a source quest's marker) is dropped by the build, so the ref shows at the game's start as the
   studio shows it. To use a carried parent as a state, list it in the states.
   A Hist's states are the Eldergleam's and the Gildergreen's: one model, a second static whose alternate textures
   swap its look, each on its own parent (tools/places/own_bases.py; the looks are made on the machine from the
   Hist's own textures by tools/places/hist_states.py). A place with a sick Hist has three parents: sick (enabled
   at the start), healed and dead (disabled); each state lists all three in `parents`.
3. **A dead Hist (an ending):** the tree's dead twin (King of the Murkmire's `*Dead` Hist beside each living one: the
   build swaps it for ours, crown cut away, bark bleached bone grey) on the dead parent; the living tree, its sap
   pool, its clutch of eggs and its lanterns off with it, so the eggs go with the tree and the pool goes cold; the
   village's people the ending switches off in `hide`.
4. **A sick Hist:** the sick twin (`ArgoniaHistTree01Sick` or `ArgoniaHistTree04Sick`: bark greyed and blotched with
   black weeping lesions, crown yellowed, browned and half bare) at the living tree's pose on the sick parent, and
   the fouled pool (`ArgoniaHistSapPoolFoul`) at the amber pool's spot on the same parent; the living tree and its
   amber pool on the healed parent. King of the Murkmire's dead roots and dead glands round it add to it. The sick
   look must read from across the place: capture it far, middle and close (`look ... --state`) beside the healed
   state, and judge whether a stranger would say the tree is sick.
5. `key` lists the refs that make the state recognisable; the promises check fails a state sentence with no state
   row and a state with no key shown in it.
6. Check each state as the player sees it: `python -m tools.places states <place_id>` lists them and what each hides;
   `look <place> at <key ref> --state <state>` for a capture per state (its people drawn as named stand-in figures where the state has them; `--people` draws them in any capture); the owner chooses it in the studio's Quest
   state switch (both views), where his edits are marked with the state they were made in.
