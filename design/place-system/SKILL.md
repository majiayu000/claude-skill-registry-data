---
name: place-system
description: The map of Argonia's place skills. What a place draft of ours is (its source carried whole and adapted by hand), the order of work from a place's record to its game files with the sub-skill for each step, who decides what, the working method, the hand-over bar, and how the lead briefs and continues the one agent that owns a place. Read it first, before drafting, changing, checking or handing over any place of the new world, and before briefing a place agent.
---

# The place system

Every place skill is one step of one path. This page is the path and says which skill to open; each skill holds
the recipe for its step.

## What a place draft of ours is

A place of the new world is its **source place** (a town, camp or ruin of a plugin we hold, chosen as the closest
match to the place's record) carried onto our ground **whole**: every source piece inside the footprint at one
transform and height, the chosen part of the source's ground under it, and what already works in the source
carried with it (rooms and door pairs, walks, patrols, furniture and idle markers, lights with fixtures, ownership,
its own walking mesh). The drafter then **adapts it by hand**, looking, until it reads as the record: adapt to our
ground, relabel, prune, move, add. The Hist's sap pool, lights, stations and plant clearance are laid by their
stages, and each is looked at.

Where `place-source` shows that most of any source would be thrown away, the place is instead **designed and placed
by hand from carried components**: whole buildings lifted with their door pairs and furnished interiors from the
mods we hold and vanilla, each piece treated as its author did, never a new building made; the same steps follow.

The draft is the place files under `newworld/places/<place_id>/`; the drafter's calls go in `place.json`'s `draft`
block, hand changes through `look commit`. The file contract is `docs/design/place-studio.md`; never write mod
record or asset content into a place file.

Doors, at every step: every building we place is either one never designed for a door (an open tent, a platform
tower) or one with the door it was designed with; never a closed, unenterable building. A building's source load door
is kept exactly, in its sitting relative to the building, as part of the building: it moves, swaps, seats and sinks
with it, partly underground where its source has it so; a swapped-in building or room brings its own door. No swap,
refit or culture pass touches it; only our pair is ours, re-pointed to our room, in and back out. A building whose
source placement left it closed takes the door its maker hangs on that model elsewhere, exactly so (another mod's
placement read before Black Marsh & Valenwood's), or is swapped or left out. The detail is [place-doors](../place-doors/SKILL.md).

## Who decides what

- **The place record is the brief.** `python3 -m tools.newworld.place_card <place_id>`: summary, `look`, people,
  promises (`gives`), dangers, hooks and the `source` note. What the record does not support is pruned; what it
  needs and the source lacks is added.
- **The place's character is the brief for every layer**: the record's `idea`, `conflict` and `arrival` notes,
  written at `place-plan` step 1 (`docs/design/town-character.md`). People, routines, rooms, dressing, stock, story
  and talk are each made against them.
- **The lead designs a city** as a place in a game (`place-design`): what each building is for, who works it, when
  it is open. A town's or village's design is the drafter's, read by the lead before rooms are made.
- **The drafter** makes the judgement calls: the source, its grade, how much of its ground to bring, the transform, every
  adaptation, where an added building stands, people's spots, quest spots, what is accepted after looking.
- **The tools** lay the baseline, carry what works, measure and check. Their checks are the floor, never the finish.
- **Hand placement is authoritative** for every later tool (`place-change`).
- **The owner judges look.** He edits and notes the place in the studio; what he changed is never moved again, with
  one exception: a rule of his made after he placed a thing governs it. Where his own placement breaks such a rule
  (a hostile within the distance of a friendly stop), the agent moves it the least distance that meets the rule,
  along the line he chose, and tells him what moved and why.

## The order of work, and which skill to open

The owner's standing rulings about a place are rows of its `rulings.jsonl`, beside those for every place in
`newworld/places/rulings.jsonl`. Read them with `python -m tools.places rulings <place> [words]` at the start of every
pass, whatever the brief says, and again before every hand-back. The look verbs that add, duplicate or swap a piece
answer with the rulings it breaks or touches (`rulings` in the answer): a line marked BREAKS is undone or changed at
once, never handed back. The draft check and the build's `rulings` check fail on any piece that breaks a machine rule.
A row is `{id, words, source, touches}`; its `rule` field, where one is given, is the machine rule itself (an object the
check reads), never prose: what a ruling means in words goes in `means`.

| Step | What | Skill |
|---|---|---|
| 1 | The place's record: what it is, what it promises, its danger, who lives there by race (its demographics, from its region's) | `place-research` |
| 2 | Read the record as the brief, with the place's lore dossier and UESP page; write the place's character into its record (`idea`, `conflict`, `arrival`; `docs/design/town-character.md`); make the promise list (record, people, quests, each quest state); write `draft.plan` | `place-plan` |
| 2b | Find and judge the source: site from our record and the region's look first, then the test list; measured and looked at outside and in its rooms, graded on look, site and buildings; each option a base plus donors, beside the option designed and placed by hand from carried components; the answer to the owner; the pin | `place-source` |
| 3 | How much of the source's ground to bring; the baseline laid at one transform; the source's rooms, walks and mesh carried; the place fitted to our ground (mounds, sinks, banks) | `place-site` |
| 3a | The settlement's design, sized to its kind and the source's grade: quarters, a building for every trade, a room behind every door, functions where a walker needs them, the first view inside each way in, signs and locks, the table of every building | `place-design` |
| 4 | Adapt to the record and the design: first the like-for-like swap pass by hand (pieces of another culture swapped for held ones that fit, from the piece index, judged by eye), then relabel, prune, move, add (an added building placed where it can be walked to) | `place-adapt` |
| 5 | Rooms: carried, added from one other source, inner doors, names; a room made new from a kit (an empty copy, its door added) or a copied room grown by one; each household its own room (no two rooms near copies) | `place-rooms`; `place-kit-rooms` |
| 5a | Doors, outside and in: every building has no door by design or the door it was designed with, kept exactly in its sitting as part of the building, moving, seating and sinking with it, never swapped; each re-pointed to its room, in and back out; arrivals, the name each shows; the door check green | `place-doors` |
| 6 | A town's ways in (its world map marker at the arrival, by `world-build`'s map markers; each road, landing, travel stop and the arrival designed as a sequence of views to the heart, by town-approaches.md), its streets, lanes and squares; the walking mesh carried from the source; what a hand change does to it; spurs to what is added; patrols | `place-streets` |
| 7 | Every person of the place, any kind, made whole in order (who, base, face and body, voice and shared lines, clothes, what they carry, bed and day, service, talk, law, quest use): `place-npcs` is the person's map and owns the base, the day and the services; then the law and the watch | `place-npcs`; `place-law` |
| 8 | Quest things and persons placed where a player finds and recognises them, hostiles and hidden things far from the place's people and out of their sight; the sight test; each quest state built and checkable | `place-story` |
| 9 | The rules then a look: light and fire (lights with fixtures, lanterns, the camp fire) | `place-light` |
| 9a | The grounds: bare ground, each living Hist's sap pool, stations and a promised shrine, things outdoors | `place-grounds` |
| 9b | Each room furnished by hand for its household, no wall one plain colour, where people spend the day, point sounds, collision boxes | `place-dressing` |
| 9c | The signs and banners that say whose the place, its locales and its single things are, chosen from the palette (`search palette`) as the place needs | `place-signs` |
| 10 | Look, probe and act in the studio's 3D scene; the hand-over look | `place-look` (the inner loop of every step) |
| 10a | The place's map (Map, minimap, Services, Ways in in the studio): made by itself from the place files whenever its draft bundle changes; read it as a check that every building, service and way in is what the record says | `place-check` (step 6) |
| 11 | Verify once at the end: draft check, seat, build with the carried mesh, the build's checks (footing among them), the promises check green | `place-check` |
| 11a | Walked in the game by an agent, the place's tree laid by the bench (no deploy in the loop): each way in, each front, each door and room, stills read by an inspector; each fault a row with the spot it was seen from, a block forced past by console so everything owed behind it is checked in the same turn, back to the drafter in one batch, re-checked by one still there; each fault class given an earlier check; the deploy last, then one whole walk of every place; only what an agent cannot judge goes to the owner | `place-walk` |
| 12 | Who each person is: race and sex cast to the place's demographics, each built on a source actor of that race and sex, names, households; after the people are placed at step 7 | `place-people` |
| 13 | What the place holds, every promise delivered | `place-stock` |
| 13a | General dialogue for everyone of the place (not a quest's lines): talkers, speaker briefs, lines; written as soon as the place's people and their spots are committed, before hand-over | `talk-write` |
| 14 | Any change to a drafted place; the owner's notes and variants | `place-change` |
| 15 | Only when the owner chooses to finalise a save of his own studio edits: record, build, one commit, the Atlas redrawn, lessons, talk for anyone still without lines, report. No step waits on it: the place's game files are made from the agents' committed draft | `place-lessons` (the finalise chain) |

Steps 3 to 13 build against the promise list: each turns its rows `built` with their evidence, and `draft check`
fails what is still unsaid or unbuilt, so nothing promised is first found missing at the end.

Which skill for a common job:

| Job | Open |
|---|---|
| A first draft | `place-plan`, `place-source`, then 3 to 11a in order |
| A source questioned, or a place's source to choose | `place-source` |
| What each building is for; a shut shell; a trade with no building | `place-design` |
| A fault seen in the game: grass on a street, a fallen sign, a dark room, a door's text | `place-walk` (where it goes back) |
| Moving, sinking or deleting a structure | `place-look` (the hands, `look commit`); what counts as a structure is in `place-site` |
| A post or leg short of our ground | `place-site` (mounds, sinks) |
| A site that is unfit (margin band, too near a place, under water, steep) | `place-plan` (`site`), then `place-site` (`shift`) |
| A source thing that makes no sense for our place | `place-adapt` |
| A carried piece drawn wrong in the game while its record is right (white planes in a crown, mud on a fire's logs) | `place-site` (Lay the baseline, step 6: texture swaps on the mesh we ship) |
| A building or room the story needs | `place-adapt`, then `place-rooms` |
| A ruin, cave run, hall or chamber no source cell holds as it is (made new from a kit, or a carried room grown) | `place-rooms` (when to make one), then `place-kit-rooms` |
| An outdoor stone structure no source holds whole (a plaza, terrace, shrine platform, quay edge, stone house) | `place-kit-structures` |
| A door: its leaf against its frame, a gap or a crossing, a door in thin air, a door given a room, swapped, moved or scaled; its pair, arrival or the name it shows | `place-doors` |
| A room's fit to its building, its light, water or private flag | `place-rooms` (Fitting the building outside, Cell settings) |
| Furnishing a room, its tableware, soft goods, books and hangings | `place-dressing` (Furnishing a room); what it holds, `place-stock` |
| A sign or banner: a faction's, a trade's, a household's; swapped for a source's or placed fresh | `place-signs` (Banners and signs) |
| A light, lantern or fire: a glow with no fixture, a dark room, a lantern in the air | `place-light` |
| A sap pool, a station, a shrine, bare ground or a thing outdoors | `place-grounds` |
| A room's walking mesh | `place-streets` (A room's walking mesh) |
| A streets, doors or people check failing | `place-streets` or `place-npcs`, as `place-check`'s table says |
| A place's world map marker: that it has one, its type, its name, where it stands (at its arrival) | `world-build` (the map markers: `MARKER_TYPE` in `tools/newworld/world/mapdata.py`, then the marker plugin); every new place has one |
| A quest thing with no spot | `place-story` |
| A place that reads as parts, not one place; what its people do, say and are known for | the place's character notes (`place-plan`, step 1; `docs/design/town-character.md`) |
| An owner's note | `place-change` |

Read `docs/design/consistency.md` before any work: one world, told the same everywhere, and which side changes when two disagree.

## The working method

- **One agent at a time owns a place**, a `place-drafter`, from the record to the hand-over (or one change to a
  drafted place), and works through it iteratively: do, look, judge, do more. Running short of room is never a
  reason to stop: its context compacts itself, and everything a successor needs is in STATE.md and the ledgers.
- **A short STATE.md** for the place (at most 50 lines, current truth: what the place is, the source and transform,
  what is done, the last check verdicts, what is next, decisions made) lives beside its notes and is kept current.
- **Eyes and hands first.** Look (`look overview`, `at`, `section`), measure (`look probe`), change one thing, look
  again. Measure for truth, look for judgement.
- **Distances are game units, written with their metres, converted by the tool.** The game measures in units,
  70 to a metre (Bethesda's scale: a unit is 1.428 cm), and a cell is 4,096 units (58.5 m) a side. Every distance
  written down, in a note, a fault row, a verdict, a caption, a hand-back or a report to the owner, has its unit and
  its metres together, as the tools print it ("3,186 units (45.5 m)"). Convert with `python3 -m tools.game_units
  <units>`, never in your head: 3,186 units is 45 m, not 3.2 km. A tool that prints a distance, a check's finding
  message among them, prints it with `tools.game_units.say`, never `{d:.0f} units` (the repo's units sweep,
  `tools/tests/test_game_units.py`, refuses it in every lane check). The walk's ledgers and captions refuse a distance without its unit, or metres that do not
  match the units beside them (`python3 -m tools.game_units lint "<text>"` shows the conversion). Every skill that
  measures (the world's, a place's, a walk's) works to this line.
- **Every change is tested against "did this break something that worked?"**: a joint that met, a door that
  landed, a walk that ran, a person's spot that was reached.
- **Real shapes, not boxes.** A piece is its mesh in its pose: its feet, the surfaces stood on, its eaves, a tree's
  root collar, a stair's end lines. A box is only a first reject.
- **Many captures from many sides**, at eye level and from above, with sections on two axes. Routine before and
  after looks at a small size; full size for a final judgement. A place is never judged from one or two views.
- **Question every capture.** Ask whether it shows its subject (out of frame, behind a crown, the camera inside a
  solid); a failed capture is retaken. Nothing is called missing or broken until a `look probe` agrees. When
  something looks impossible, suspect the viewer first (`look truth`).
- **What the studio cannot show, the game walk does.** Grass is judged on the `strip` sheets that draw it; light,
  physics settling, music and door text are judged in the game on the place's walk (`place-walk`), never from a
  studio still.
- **Heavy steps once.** `draft check`, the build and `check` take minutes each and share the machine-wide lock: run
  them at the end, under `tooling/job_guard.sh`, after committing the place files by path.
- **Fix the class, not the case.** When a tool misleads, blocks or cannot show what is needed, mend it with its test
  (or name the fault exactly for a tool lane) and say it once in the skill that owns it; then carry on.
- **Never bend a place to a check, or a check to a place.** A check that disagrees with how Skyrim does it is the
  tool's fault. A finding seen to be right as built is accepted with its reason (`place-check`), never hidden.

## The time log

While a pass is open (`timelog <place> pass start`, which creates the log; nothing is written outside one, and only from the worktree that started it), every `python -m tools.places` verb appends a row to `newworld/places/<id>/timelog.jsonl` when it ends (what, how long,
its queue wait under job_guard). The drafter adds the meaning: `timelog <place> phase "<step>"` at each step of the
order of work above (plan, site, adapt, streets, rooms, routines, story, dressing, stock, check, walk loop, fixes after
lead's read, `tool fix: <tool>`, waiting on lead) and `timelog <place> pass start|end "<ask>"` around each pass the
lead sends. `timelog <place> report [--md]` gives wall time by phase and by kind of activity, the ten longest commands,
builds, full walks and each pass's elapsed time; the drafter's hand-back carries its table, so the lead and the owner
see where a place's time went. The log is committed with the place. It stays small by design: `timelog.jsonl` is the current part, and once it
holds 400 KB the next row closes it as `timelog-0001.jsonl`, `timelog-0002.jsonl`... (the report reads them all, in
order). A log already over the size is split by `python -m tools.places timelog <place> roll` (`all` for every place):
run it in your worktree before you commit the place's files; it is safe to run again.

## The hand-over bar

A place is drafted to this bar; the owner may open and edit it in the studio as soon as its files are committed,
with builds and checks run beside his editing:

1. `look <place> probe --all` reports nothing open (accepted faults listed with their reasons).
2. `draft check` PASS, `needs check` PASS, `seat` 0 refs moved, the build's checks green (footing: every leg on the ground, every door clear of it) with accepted
   findings named, `units` and `units --joints` read and every flag mended or accepted (`place-check`).
3. `look survey` of the place and of every structure read; the playwalk tour walked and read (its strips and map
   whole, full size where a strip is doubtful and at every door, stair, bridge end and quest spot) and every room's
   entering view read; no PLACE tile and no "cannot be walked to" left. A place that passes its checks but has not
   been walked is not done: a full walk, the issues fixed and only their views recaptured until none is left, then
   a full walk again, until one is clean (`place-check`).
4. Every sentence of the record's `look` matched to an image that shows it; a line not yet met named.
5. Every named person with a role has a bed, a work spot and a sleep package; every quest thing and person at the
   place has a spot a player finds and recognises (`place-story`).
6. A place sharing its source with a place laid earlier passes `look <place> versus <other>` read whole (the same
   views of both on one sheet), confirming what its plan's `differs` fixed.
7. The place walked in the game and a walk clean (`place-walk`), its sheet and the inspector's tables kept.
8. The owner captures taken (each side at eye level, each structure the record names, each room a story needs).
9. The final build and check come after the LAST edit of any kind to the place's files; `python3 -m tools.places
   handover <place_id>` says "built check current" (the consistency stage's rule, `edits/` aside).
10. Every note the owner submitted is answered and closed (`notes done`), its change landed on main over his open
   session: `handover` fails while one stays open past its answer time. No step waits on his studio review, Save
   or finalise: the place goes on to its game files from the agents' committed draft. His studio is his to use when he
   wishes; Save and finalise are his alone, and an agent never finalises, above all over his studio edits.
11. Every person of the place has general lines at hand-over (step 13a, `talk-write`); quest lines come when each
   quest is built.
12. The hand-back names each structure added or swapped in the pass and, for each, the rulings rows it was held to
   (`rulings <place> <its words>`), with how it meets each.

## Planner sessions: how the lead runs place work

- **Brief a `place-drafter`** with: the place id and its record; the source chosen, or the ask to choose it by
  `place-plan`; the path of the place's STATE.md; what "done" is (the hand-over bar above: every check, the read
  survey, the captures); the owner's rulings that bear on it. Never offer running short of room as a reason to stop.
- **Continue the drafter while it is warm, succeed it when cold.** Before more work on its place goes to it (the
  owner's notes, a walk's faults), `python3 tooling/agent_idle.py <id>`: exit 0, SendMessage to it; exit 3 (idle past
  the hour its stored context lasts), never wake it: start a new `place-drafter` briefed as above plus
  `agent_idle.py handover <id> --out <file>`. A drafter is never succeeded for its context size: it compacts itself at 400k and stays the same agent. Never two agents on one place at once.
- **Split only tool work** into separate lanes (`deliver`): a tool fault the drafter names becomes a tool lane while
  the drafter carries on.
- **A brief never asks for a full gate**: a lane runs the scoped gate its change reaches.
- **Hand the place to the owner's studio first**: as soon as its files are committed it is his to open and edit;
  builds and checks run beside his editing, never before it.
- **Read the final captures yourself** before telling the owner anything; a passing check is not a look.
- **Record your own calls** as "decided by the lead, for the owner to confirm" in `docs/owner-rulings.md`; when
  unattended, decide and carry on: never ask or wait.

## Where place work is done and how it lands

- **Every place agent works in its own worktree**, never in the main tree: the main tree is the tree the studio
  serves, and it only ever holds what has landed plus the owner's own saves and session. Each worktree has its own
  look daemon, session and port and builds its own copy of the C# place builder. Its `out/` is its own: its builds,
  built checks, plugin, maps and navmesh land there and never in the main tree's, and a place it has not built is
  judged by the main tree's built check; only the heavy caches no tree's files change (converted models and shapes,
  the asset catalogue, source bundles, the world's build) are links to the main tree's (`tools/places/outlink.py`,
  laid out on every run). Nothing of a lane's `out/` moves into the main tree's at landing.
- **Commit the place files by path on the lane's branch**, in small steps, and leave the worktree clean. Every
  tool writes a place's row files in the contract's canonical order; a script of your own writes them through
  `tools.places.hands.write_rows` (or runs `python -m tools.places.canonical <place>` before committing), never by
  appending lines.
- **Build and check the place as your own work** (`tooling/check_my_place.sh <place_id>` under
  `tooling/job_guard.sh`) before landing a change that moves what the build reads: the built check of your tree is
  the place's proof, and nothing builds or checks it again at landing. When the game files cannot be made from your
  files (the writer stopped, as on two records with one form id) it checks nothing and stamps nothing: cure the build,
  run it again. A built check is judged by content against the tree that asks: one built from identical files by
  another tree counts, and a build from a tree with other files never makes yours stale. A check stale only because
  code or shared records changed is owed, not failed: the consistency stage lists it with its command.
- **Land with two commands**: `make land GATE_BASE=origin/main` in the worktree (the lane check: the guard, ruff, the
  tests beside changed code, the changed place's draft check, data parses; what its own steps write from your files,
  the form ids, the time log, the place files put in canonical order, the world tables and the tally, it commits by
  path itself, and a reorder keeps the place's own check standing; it stamps the tree green), then
  `tooling/land.sh <worktree>` (seconds: rebase on `origin/main`, push, the studio's tree levelled, the worktree
  removed). A conflict is the only refusal; it names the files. Main is judged after, by the shared test's table (`tooling/ready_build.sh`).
- **Two lanes may work one place side by side.** Each takes the next free form id from the map it started from, so
  their new pieces meet on the same ids; the landing settles it: after its rebase, `land.sh` gives the lane's new keys
  ids main has not taken (`python -m tools.places.formids settle origin/main <place>`) and refuses a place where two
  keys hold one id. A form id is never written by hand: `python -m tools.places.formids clashes [<place>]` lists every
  id two keys hold, and `formids renumber <place> <the later key>` gives one a fresh id.
- **Every rebase merges the ledgers by their rows** (the red lessons, the work pile, the owner's items and asks, the
  rulings, each place's owed lists, time log, walk faults and form ids): the merge drivers `.gitattributes` names are
  registered for every worktree by `tooling/git_merge_setup.sh`, which `make land` and `land.sh` run, so a rebase
  you run yourself merges the same way and a row another lane moved on (a red closed, a card marked) stands once. A
  ledger is never settled by keeping both sides' lines: where a rebase stops on one, `python3 tooling/ledgers.py
  single <file>` keeps each key's settled copy; read what it kept, commit it by path. The lane check fails on a
  ledger holding one key twice, a conflict marker or two form id keys on one id (`python3 tooling/ledgers.py check`,
  under a second).
- **Before a places deploy, refresh once**: `python -m tools.places refresh` under `tooling/job_guard.sh` builds every
  place once and checks every place once, so each check reads the plugin the deploy sends (the deploy refuses any
  other); never a loop of build and check place by place, which rewrites the plugin at each build.
- **The studio shows the latest by itself.** Every landing, every commit pushed from the main tree, the studio's
  start, every minute after and every opened place level the main tree with `origin/main`
  (`tooling/level_main.sh`), and the studio restarts itself for landed studio code once the owner has nothing in
  flight. Nobody fast-forwards, restores or restarts anything by hand.
- The heavy steps, and the look daemon that opens a place's scene, are admitted machine-wide by measured memory
  (`tools/places/heavy_lock.py`): each starts when the memory free then covers its kind's measured peak, so as many
  places are worked at once as the machine holds, never a fixed count of agents; `python3 -m tools.places.heavy_lock
  status` shows what runs, what waits and each kind's need. Touch nothing in the place while a build or `draft check`
  is running.

## How the skills learn

The owner's finalised edits run `place-lessons`, which rewrites the sub-skill that owns each fault class.

Each walk's lessons go the same way, into the sub-skill that owns the step (place-walk for what a walk records and how it judges). When a skill has grown past one job, it is split into sub-skills this map routes to, never lengthened by appending.

## Tested on

Every place change faces the tests in docs/design/what-your-change-is-tested-on.md. Read the section for the change before starting it, and run its command before the change joins main.
